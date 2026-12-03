import os
import unittest
from unittest.mock import patch

from fastapi import HTTPException

from backend.security import (
    is_valid_api_token,
    require_api_token,
    require_wazuh_token,
    websocket_api_token,
)


class TokenAuthenticationTests(unittest.TestCase):
    def test_api_token_is_required_and_compared(self):
        token = "a" * 43
        with patch.dict(os.environ, {"SIGNALFUSION_API_TOKEN": token}):
            with self.assertRaises(HTTPException) as missing:
                require_api_token(None)
            self.assertEqual(missing.exception.status_code, 401)

            with self.assertRaises(HTTPException) as incorrect:
                require_api_token("Bearer " + "b" * 43)
            self.assertEqual(incorrect.exception.status_code, 401)

            self.assertIsNone(require_api_token("Bearer " + token))

    def test_unconfigured_or_short_tokens_fail_closed(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(HTTPException) as missing:
                require_api_token("Bearer " + "a" * 43)
            self.assertEqual(missing.exception.status_code, 503)

        with patch.dict(os.environ, {"SIGNALFUSION_API_TOKEN": "short"}):
            with self.assertRaises(HTTPException) as too_short:
                require_api_token("Bearer short")
            self.assertEqual(too_short.exception.status_code, 503)

    def test_wazuh_token_is_separate_from_dashboard_token(self):
        api_token = "a" * 43
        webhook_token = "b" * 43
        with patch.dict(
            os.environ,
            {
                "SIGNALFUSION_API_TOKEN": api_token,
                "WAZUH_WEBHOOK_TOKEN": webhook_token,
            },
        ):
            with self.assertRaises(HTTPException) as rejected:
                require_wazuh_token("Bearer " + api_token)
            self.assertEqual(rejected.exception.status_code, 401)
            self.assertIsNone(require_wazuh_token("Bearer " + webhook_token))

    def test_websocket_token_is_read_from_subprotocol(self):
        token = "a" * 43
        self.assertEqual(
            websocket_api_token(f"signalfusion, bearer.{token}"),
            token,
        )
        self.assertIsNone(websocket_api_token("signalfusion"))
        with patch.dict(os.environ, {"SIGNALFUSION_API_TOKEN": token}):
            self.assertTrue(is_valid_api_token(token))
            self.assertFalse(is_valid_api_token("b" * 43))


if __name__ == "__main__":
    unittest.main()
