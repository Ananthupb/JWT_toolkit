# JWT Security Testing Toolkit 🛡️

A lightweight, modular Python toolkit designed to test JWT (JSON Web Token) implementations for common security vulnerabilities. This tool automates the process of parsing tokens, performing "none" algorithm attacks, and verifying server-side acceptance.

## ✨ Features

- **JWT Parsing**: Automatically decodes Header and Payload without needing a secret key.
- **None Algorithm Attack**: Generates a modified token with the `alg` set to `none`, stripping the signature to test for insecure validation.
- **Automated Request Testing**: Sends the modified token to a protected endpoint and reports the server response.
- **Modular Structure**: Easy to extend with new attack vectors in the `attacks/` directory.

## 🛠️ How It Works

The toolkit follows a logical flow to test JWT security:

1. **Decoding**: The tool splits the provided JWT into its three components (Header, Payload, Signature) and base64-decodes them for analysis.
2. **Payload/Header Modification**: The `none_alg` attack modifies the header to set `"alg": "none"` and re-encodes it.
3. **Attack Execution**: It constructs a new JWT without a signature.
4. **Validation**: The new token is sent to the specified URL via an `Authorization: Bearer <token>` header to check if the server incorrectly accepts it.

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- `requests` library

### Installation

1. Clone or download this repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Usage

Run the main script and follow the interactive prompts:

```bash
python main.py
```

**Steps to use:**
1. Provide the **JWT Token** you want to test.
2. Provide the **Protected URL** where the token is used.
3. The tool will output the HTTP status code from the server. A `200 OK` or similar success status after the "none" attack indicates a critical vulnerability!

## 📁 Project Structure

- `main.py`: The entry point for the toolkit.
- `jwt_parser.py`: Handles JWT decoding and encoding logic.
- `sender.py`: Manages HTTP requests to the target server.
- `attacks/`: Contains specialized attack modules (e.g., `none_alg.py`).
- `banner.py`: Displays the tool's visual interface.

## ⚖️ Legal Notice

This tool is for **educational and authorized security testing purposes only**. Unauthorized testing against systems you do not own or have explicit permission to test is illegal. The developers assume no liability for misuse or damage caused by this tool.
