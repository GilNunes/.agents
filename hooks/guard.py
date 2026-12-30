#!/usr/bin/env python3
"""preToolUse hook for Copilot. Refuses whatever would leave this machine, at every permission level, until the user's
own last message asks for it: a push, a pull request, a comment or a reply on one, or a change to a ticket.

It refuses instead of asking, because VS Code answers a hook's question by itself under "Allow all". A subagent is always
refused. It is a safety net and not a sandbox: it knows the usual commands and tools, and a script can hide a push from it.
"""
import json
import os
import re
import shlex
import sys
from pathlib import Path

WAIT = ("Nothing leaves this machine until the user asks for it, and their last message doesn't start with that. Finish the local "
        "work, show what you would send, and stop. Tell them what to type, such as `ship`, `push`, `create the PR`, "
        "`comment on the ticket`, `reply to 1 and 3`, or `post 1 and 3`. Don't try another way.")
SUBAGENT = "A subagent never sends anything. Put it in your reply. The Orchestrator sends it when the user asks."

# How the user's message has to start. It can be longer: "reply to 1 and 3", "ok, push it".
ASKS = re.compile(r"""\W*(?:(?:ok|okay|yes|yep|please|now|then|and|great|thanks|go\ ahead|commit(?:\ (?:it|this|everything))?)\b[\s,.!:]*)*
    (?:(?:ship|push|send|post|publish|approve|recheck|merge)\b
     |request\ changes\b|reply\ (?:to|on)\b|comment\ on\b
     |(?:create|open|update|close|mark)(?:\s+(?:the|a|an|this|that|my|new|draft))*\s+(?:pr|mr|pull\ request|merge\ request|ticket|issue)\b)""",
                  re.I | re.X)

SERVICES = re.compile(r"jira|atlassian|confluence|git-?hub|git-?lab|gerrit|bitbucket|azure|slack|teams|linear|mail", re.I)
READS = {"get", "list", "ls", "search", "read", "view", "show", "find", "fetch", "lookup", "status", "diff", "checks",
         "checkout", "clone", "watch", "download", "log", "query"}
WRITES = {"add", "approve", "archive", "assign", "cancel", "close", "comment", "create", "delete", "develop", "dismiss", "edit",
          "fork", "link", "lock", "mark", "merge", "move", "new", "note", "post", "publish", "push", "ready", "remove", "rename",
          "reopen", "reply", "rerun", "resolve", "review", "send", "set", "submit", "sync", "transfer", "transition", "trigger",
          "unlink", "unlock", "update", "upload", "worklog", "write"}


def writes(words):
    """The first word that is a verb we know says whether a command or a tool changes something."""
    return next((word in WRITES for word in words if word in READS | WRITES), False)


def words_of(command):
    """Shell words, with a quoted text as one word. The body of a heredoc that only fills a file is left out."""
    command = re.sub(r"(?m)^(.*\b(?:cat|tee)\b.*<<-?\s*(['\"]?)(\w+)\2.*)\n(?:.*\n)*?\s*\3$", r"\1", command)
    try:
        lexer = shlex.shlex(command.replace("\\\n", " "), posix=True, punctuation_chars="();<>|&\n")
        lexer.whitespace_split, lexer.commenters, lexer.whitespace = True, "", " \t\r"
        return list(lexer)
    except ValueError:  # a quote that never closes
        return command.split()


def programs(command):
    """(name, arguments) for each program in a command that this hook knows, also inside `bash -c`."""
    words = words_of(command)
    for at, word in enumerate(words):
        name, args = word.rsplit("/", 1)[-1], words[at + 1:]
        end = next((i for i, arg in enumerate(args) if arg and set(arg) <= set("();<>|&\n")), len(args))
        if name in ("git", "gh", "glab", "jira", "acli", "curl"):
            yield name, args[:end]
        elif name in ("bash", "sh", "zsh", "eval"):
            for arg in args[:end]:
                if " " in arg:
                    yield from programs(arg)


def git_subcommand(args):
    """`-C /x push origin` -> "push" """
    at = 0
    while at < len(args) and args[at].startswith("-"):
        at += 2 if args[at] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") else 1
    return args[at] if at < len(args) else ""


def api_writes(args):
    """`gh api` reads unless it has another method, fields to send, or a GraphQL mutation."""
    text = " ".join(args)
    method = re.search(r"(?:-X|--method)[ =]?(\w+)", text)
    if method:
        return method.group(1).upper() != "GET"
    if "graphql" in args:
        return "mutation" in text
    return any(re.match(r"-[fF]|--(raw-)?field|--input", arg) for arg in args)


def curl_writes(args):
    """True for a request that changes something on another machine. Testing a local server is local work."""
    text = " ".join(args)
    if "-G" in args or "--get" in args:
        return False
    method = re.search(r"(?:-\w*X|--request)[ =]?(?:POST|PUT|PATCH|DELETE)\b", text)
    body = re.search(r"(?:^| )(?:-\w*[dFT](?=$|[ @{\[])|--(?:data|json|form|upload-file))", text)
    if not (method or body):
        return False
    hosts = [m.group(1) for m in (re.match(r"https?://(?:[^/@]*@)?(\[[^\]]*\]|[^/:?]+)", arg) for arg in args) if m]
    local = re.compile(r"localhost$|127\.|0\.0\.0\.0$|\[::1\]$|host\.docker\.internal$|.*\.(?:localhost|test|local)$")
    return any(not local.match(host) for host in hosts) or (not hosts and bool(SERVICES.search(text)))


def sends(name, args):
    plain = [arg for arg in args if not arg.startswith("-")]
    if name == "git":
        return git_subcommand(args) in ("push", "review", "send-email")
    if name == "curl":
        return curl_writes(args)
    if name in ("gh", "glab") and plain[:1] == ["api"]:
        return api_writes(args)
    return writes(plain) or (name == "gh" and plain[:2] == ["workflow", "run"])


def command_sends(command):
    return any(sends(name, args) for name, args in programs(command))


def tool_sends(name):
    """MCP tools are called <server>-<tool>, such as atlassian-addCommentToJiraIssue."""
    return bool(SERVICES.search(name)) and writes(w.lower() for w in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])", name))


def asked(session):
    """True while the chat works on a message in which the user asks to send something."""
    home = Path(os.environ.get("COPILOT_HOME") or Path.home() / ".copilot")
    last = ""
    try:
        with open(home / "session-state" / session / "events.jsonl", errors="replace") as lines:
            for line in lines:
                if '"user.message"' not in line:
                    continue
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                data = event.get("data") or {}
                by_machine = event.get("agentId") or data.get("source") or data.get("isAutopilotContinuation")
                if event.get("type") == "user.message" and not by_machine:
                    last = data.get("content") or ""
    except OSError:
        pass
    return bool(ASKS.match(last))


def refusal(payload):
    """Why a tool call may not run, or None."""
    name, args = payload.get("toolName") or "", payload.get("toolArgs")
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except ValueError:
            args = {}
    command = str(args.get("command") or "") if isinstance(args, dict) and name in ("bash", "powershell") else ""
    if not (command_sends(command) if command else tool_sends(name)):
        return None
    if payload.get("agentId"):
        return SUBAGENT
    return None if asked(payload.get("sessionId") or "") else WAIT


if __name__ == "__main__":
    reason = refusal(json.load(sys.stdin))
    print(json.dumps({"permissionDecision": "deny", "permissionDecisionReason": reason} if reason else {}))
