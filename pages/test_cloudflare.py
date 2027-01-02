"""The reports may only go to Cloudflare while the site is closed to strangers."""
import unittest
from unittest import mock

import cloudflare

SITE = f'https://{cloudflare.NAME}.someone.workers.dev'
LOGIN = (302, 'team.cloudflareaccess.com')


class LockTest(unittest.TestCase):
    def check(self, answers, site=SITE):
        with mock.patch.object(cloudflare, 'answer', side_effect=answers), mock.patch('builtins.print'):
            cloudflare.main(site)

    def test_sign_in_everywhere_passes(self):
        self.check([LOGIN] * len(cloudflare.PAGES))

    def test_anything_else_stops_the_upload(self):
        for reply in [(200, ''), (404, ''), (403, ''), (307, cloudflare.NAME + '.someone.workers.dev'),
                      (302, 'cloudflareaccess.com.example.com'), OSError('no answer')]:
            with self.subTest(reply), self.assertRaises(SystemExit):
                self.check([LOGIN, reply, LOGIN, LOGIN])

    def test_only_our_own_address_is_accepted(self):
        for site in ['', 'http' + SITE[5:], 'https://other.someone.workers.dev', 'https://example.com']:
            with self.subTest(site), self.assertRaises(SystemExit):
                self.check([LOGIN] * len(cloudflare.PAGES), site)


if __name__ == '__main__':
    unittest.main()
