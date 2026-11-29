import unittest
from pathlib import Path


class ReleaseDispatchTest(unittest.TestCase):
    def test_token_created_release_dispatches_builds_at_tag_and_waits(self):
        workflow = (Path(__file__).resolve().parents[1] / '.github/workflows/publish-release.yml').read_text()
        self.assertIn('actions: write', workflow)
        self.assertIn('gh workflow run android-build.yml --ref "$TAG"', workflow)
        self.assertIn('gh workflow run macos-build.yml --ref "$TAG"', workflow)
        # The expected installer set is defined once, in the tested verifier
        # (tests/test_verify_release_assets.py), and the site refresh happens
        # only after it reports the release complete.
        wait = workflow.index('scripts/verify_release_assets.py --tag "$TAG" --wait')
        dispatch = workflow.index('gh workflow run pages.yml --ref main')
        self.assertLess(wait, dispatch)
        # A requested redeploy is not a refreshed page: the live data has to
        # name the release, with a second attempt before the job fails.
        self.assertIn('if promotes_version; then', workflow)
        self.assertIn('for attempt in 1 2', workflow)


if __name__ == '__main__':
    unittest.main()
