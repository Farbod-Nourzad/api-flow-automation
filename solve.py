import sys
import requests

BASE_URL = "http://10.3.10.104:3000"
TIMEOUT = 5  # seconds


def get_token():
    """Step 1: ask the API for a fresh short-lived token."""
    try:
        response = requests.post(BASE_URL + "/api/token", timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()
        token = data["token"]
        if not isinstance(token, str) or not token:
            raise ValueError("empty token")
        print("[OK] Token received")
        return token
    except (requests.RequestException, ValueError, KeyError, TypeError) as error:
        print(f"Token request failed: {error}")
        return None


def verify_token(token):
    """Step 2: verify the token within its deadline to receive a secret."""
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.post(BASE_URL + "/api/verify", headers=headers, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()
        secret = data["secret"]
        if not isinstance(secret, str) or not secret:
            raise ValueError("empty secret")
        print("[OK] Token verified")
        return secret
    except (requests.RequestException, ValueError, KeyError, TypeError) as error:
        print(f"Verify request failed: {error}")
        return None


def claim_flag(token, secret):
    """Step 3: exchange the verified token plus secret for the flag."""
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.post(BASE_URL + "/api/flag", headers=headers, json={"secret": secret}, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()
        flag = data["flag"]
        if not isinstance(flag, str) or not flag:
            raise ValueError("empty flag")
        print("[OK] Flag retrieved")
        return flag
    except (requests.RequestException, ValueError, KeyError, TypeError) as error:
        print(f"Flag request failed: {error}")
        return None


def main():
    """Run the full three-step workflow and print the flag."""
    try:
        token = get_token()
        if token is None:
            return False
        secret = verify_token(token)
        if secret is None:
            return False
        flag = claim_flag(token, secret)
        if flag is None:
            return False
        print(flag)
        return True
    except KeyboardInterrupt:
        print("\nStopped by user")
        return False


if __name__ == "__main__":
    if main():
        sys.exit(0)   # success
    else:
        sys.exit(1)   # failure
