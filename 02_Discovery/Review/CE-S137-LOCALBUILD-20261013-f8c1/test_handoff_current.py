"""CE-HANDOFF-GUARD-20261115: the live handoff must not send a session to finished work.

Cause (15 November 2026): a prompt was marked REPLACED but NEXT_SESSION.md still named it as the next task.
These checks fail on that. Run with the rest of the suite at every session start and close."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
HANDOFF = ROOT / '00_Governance' / 'NEXT_SESSION.md'


def top_block():
    """Lines of the live handoff up to the next top-level heading or a 'Previous version' line."""
    lines = HANDOFF.read_text(encoding='utf-8').splitlines()
    out = [lines[0]]
    for line in lines[1:]:
        if line.startswith('# ') or line.startswith('Previous version'):
            break
        out.append(line)
    return out


class HandoffIsCurrent(unittest.TestCase):
    def test_one_next_line_only(self):
        n = [l for l in top_block() if l.startswith('Next:')]
        self.assertEqual(len(n), 1, 'the top block needs exactly one "Next:" line, found %d' % len(n))

    def test_named_prompts_exist_and_are_not_replaced(self):
        text = '\n'.join(top_block())
        names = set(re.findall(r'Sessions/Prompts/[\w.\-]+\.md', text))
        for name in sorted(names):
            path = ROOT / '00_Governance' / name
            self.assertTrue(path.exists(), '%s is named in NEXT_SESSION.md but does not exist' % name)
            head = '\n'.join(path.read_text(encoding='utf-8').splitlines()[:12])
            self.assertNotIn('REPLACED', head, '%s is marked REPLACED but NEXT_SESSION.md still sends a session to it' % name)


if __name__ == '__main__':
    unittest.main()
