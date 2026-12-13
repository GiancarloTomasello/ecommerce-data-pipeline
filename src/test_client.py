import unittest
from unittest.mock import MagicMock, patch
import requests

from ingestion.api_client import ApiClient

def setUp(self):
    self.vars_client = ApiClient()

class testAPIClient(unittest.TestCase):

    def test_server_error(self):

        client = ApiClient()

        mock_response = MagicMock()
        mock_response.status_code = 503

        expected_json = {
        "message": "Service temporarily unavailable",
        "status": 503
        }

        mock_response.json.return_value = expected_json 

        mock_response.raise_for_status.side_effect = (
            requests.exceptions.HTTPError(
                "503 Server Error",
                response=mock_response
            )
        )

        with patch.object(
            client.s,
            "send",
            return_value=mock_response
        ):
            with self.assertRaises(
                requests.exceptions.HTTPError
            ) as error:
            
                client.call_request(
                    url="https://dummyjson.com/products"
                )

            error_response = error.exception.response

            self.assertEqual(
                error_response.json(),
                expected_json
            )