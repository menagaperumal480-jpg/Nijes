# Tensor

A minimal Mistral chat completion example using the official Python SDK and the `mistral-5-0-flash` model.

## Setup

1. Open [Mistral Studio API keys](https://console.mistral.ai/api-keys) and select **New key**.
2. Enter a name and expiration date, create the key, and copy it. The full key is shown only once.
3. Install the official Python SDK:

   ```bash
   python -m pip install mistralai
   ```

4. Set the API key in your terminal:

   ```bash
   export MISTRAL_API_KEY="your-api-key"
   ```

   For Windows PowerShell, use:

   ```powershell
   $env:MISTRAL_API_KEY="your-api-key"
   ```

5. From this project folder, run the example:

   ```bash
   python main.py
   ```

The example sends one chat completion request and prints the model's reply. See the [chat completions documentation](https://docs.mistral.ai/inference/conversations/chat-completion) for more details.
