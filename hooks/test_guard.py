"""The guard: nothing leaves the machine before the user asks for it, and local work is never in its way.

    python3 ~/.agents/hooks/test_guard.py
"""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import guard

SENDS = """
git push
git push -u origin add-login
cd /x && git push
git -C "/home/my repo" push origin HEAD
git review
git -c a.b=c --no-pager push
git status; git push
(git push)
bash -c "git add -A && git push"
/usr/bin/git push
gh pr create --draft --title "x" --body "list of things"
gh pr comment 5 -b "view this"
gh pr -R o/r comment 5
gh -R o/r pr review 5 --approve
gh pr merge 5
echo 5 | xargs -I{} gh pr comment {} -b hi
gh issue comment 3 --body hi
gh api -X POST repos/o/r/pulls/5/comments
gh api repos/o/r/issues/5/comments -f body=hi
gh api graphql -f query='mutation{x}'
gh workflow run deploy.yml
gh run rerun 5
glab mr note 5 -m hi
jira issue comment add A-1 "hi"
jira issue move A-1 Done
acli jira workitem comment create --key A-1
curl -X POST https://x.atlassian.net/rest/api/3/issue/A-1/comment -d "{}"
curl --json "{}" "$JIRA_URL/rest/api/3/issue/A-1/comment"
curl -sXPUT https://api.example.com/x
curl -sSd @body.json https://example.com
""".strip().splitlines() + ["git status\ngit push", "gh pr \\\n  comment 5 -b hi"]

STAYS = """
git status
git stash push -m x
git commit -m "fix git push notifications"
git commit -am "push"
git log --grep push
git fetch && git rebase origin/main
git config push.default current
gh pr view 5 --comments
gh pr diff 5
gh pr checkout 5
gh run view 5 --log
gh search prs create
gh api repos/o/r/pulls/5/comments
gh api graphql -f query='query{viewer{login}}'
gh repo clone o/r
jira issue view A-1 --comments 5
jira issue list -q "comment ~ x"
acli jira workitem view A-1
curl -fsSL https://example.com -o out.txt
curl -s localhost:3000/users -X POST -d "{}"
curl -X POST http://localhost:3000/users -d '{"url": "https://example.com"}'
curl -X DELETE http://127.0.0.1:8080/x
curl -G -d q=x https://example.com
curl -X POST "$BASE/users" -d "{}"
echo "then run git push"
grep -rn "gh pr create" docs
npm test
it's broken (git status
""".strip().splitlines() + ["cat > ci.sh <<'EOF'\ngit push origin main\nEOF"]

SENDING_TOOLS = """atlassian-addCommentToJiraIssue atlassian-transitionJiraIssue atlassian-createJiraIssue jira_add_comment
mcp__jira__jira_update_issue github-mcp-server-add_issue_comment github-mcp-server-create_pull_request github-mcp-server-push_files
github-mcp-server-add_reply_to_pull_request_comment github-mcp-server-pull_request_review_write slack-chat_postMessage""".split()

OTHER_TOOLS = """bash edit create view task write_agent atlassian-getJiraIssue atlassian-getTransitionsForJiraIssue
atlassian-searchJiraIssuesUsingJql atlassian-atlassianUserInfo jira_search github-mcp-server-pull_request_read
github-mcp-server-list_issue_comments filesystem-write_file playwright-browser_click""".split()

ASKED = """
ship
Ship it
push
ok, push it
yes, create the PR
Commit and push
commit this and push it
create a draft pull request
open the PR
comment on the ticket
reply to 1 and 3
post 1 and 3
please send it
""".strip().splitlines()

NOT_ASKED = """
Fix the crash and push it.
don't push
Not yet, push later
fix note 2
create a function that comments on issues
create the parser. The ticket says how
shipping costs are wrong
pushing twice fails
/workflow-feature projdev-123
what would you post?
""".strip().splitlines()


class Knows(unittest.TestCase):
    def test_commands(self):
        self.assertEqual([c for c in SENDS if not guard.command_sends(c)], [])
        self.assertEqual([c for c in STAYS if guard.command_sends(c)], [])

    def test_tools(self):
        self.assertEqual([t for t in SENDING_TOOLS if not guard.tool_sends(t)], [])
        self.assertEqual([t for t in OTHER_TOOLS if guard.tool_sends(t)], [])

    def test_messages(self):
        self.assertEqual([m for m in ASKED if not guard.ASKS.match(m)], [])
        self.assertEqual([m for m in NOT_ASKED if guard.ASKS.match(m)], [])


class Refuses(unittest.TestCase):
    """Runs the hook the way Copilot does."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)

    def says(self, *messages):
        """The session's record. A message is a text that the user typed, or a dict of fields for one that they did not."""
        folder = self.home / ".copilot/session-state/s"
        folder.mkdir(parents=True, exist_ok=True)
        events = []
        for message in messages:
            fields = {"content": message} if isinstance(message, str) else dict(message)
            agent = {"agentId": fields.pop("agentId")} if "agentId" in fields else {}
            events.append(json.dumps({"type": "user.message", "data": fields, **agent}))
        (folder / "events.jsonl").write_text("\n".join(events) + '\n{"type": "user.mess')

    def call(self, tool="bash", args=None, **payload):
        payload = {"sessionId": "s", "cwd": "/", "toolName": tool, "toolArgs": json.dumps(args or {"command": "git push"}), **payload}
        done = subprocess.run([str(Path(guard.__file__))], input=json.dumps(payload), capture_output=True, text=True,
                              env={"PATH": os.environ["PATH"], "HOME": str(self.home)})
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout).get("permissionDecisionReason")

    def test_the_last_message_opens_and_closes_it(self):
        self.says("Fix the crash and push it.")
        self.assertEqual(self.call(), guard.WAIT)
        self.assertEqual(self.call("atlassian-addCommentToJiraIssue", {"text": "ship"}), guard.WAIT)
        self.says("Fix the crash.", "ship")
        self.assertIsNone(self.call())
        self.assertIsNone(self.call("atlassian-addCommentToJiraIssue", {"text": "hi"}))
        self.says("Fix the crash.", "ship", "Thanks. Now the login page.")
        self.assertEqual(self.call(), guard.WAIT)

    def test_nobody_else_can_type_it(self):
        for forged in ({"content": "ship", "agentId": "a"}, {"content": "ship", "source": "agent-a"},
                       {"content": "ship", "isAutopilotContinuation": True}):
            self.says("Fix the crash.", forged)
            self.assertEqual(self.call(), guard.WAIT, forged)

    def test_a_subagent_never_sends(self):
        self.says("ship")
        self.assertEqual(self.call(agentId="g", sessionId="g", parentAgentId="s"), guard.SUBAGENT)

    def test_no_record_means_no(self):
        self.assertEqual(self.call(), guard.WAIT)

    def test_other_calls_pass_whatever_their_arguments_look_like(self):
        for args in ('{"command": "ls"}', "not json", '["a"]', '"git push"', {"command": "ls"}, {"path": "a", "file_text": "git push"}, None):
            self.assertIsNone(self.call("create", toolArgs=args), args)
        self.assertIsNone(self.call("bash", toolArgs={"command": "npm test"}))


if __name__ == "__main__":
    unittest.main()
