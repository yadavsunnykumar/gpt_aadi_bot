# GPT Aadi Bot

GPT Aadi Bot is an AI-powered chatbot built using OpenAI's GPT model. This project demonstrates how to integrate and deploy a conversational AI bot for various use cases such as customer support, personal assistance, or educational purposes.

## Features

- Natural language understanding and generation.
- Customizable responses and behavior.
- Easy-to-extend architecture for additional features.

## Prerequisites

Before running the project, ensure you have the following installed:

- Python 3.8 or higher
- pip (Python package manager)
- OpenAI API key (sign up at [OpenAI](https://openai.com/) to get your API key)

## Installation

Follow these steps to set up the project:

1. **Clone the Repository**

   ```bash
   git clone https://github.com/yadavsunnykumar/gpt_aadi_bot.git
   cd gpt_aadi_bot
   ```

2. **Create a Virtual Environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Environment Variables**
   Create a `.env` file in the project root and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key
   ```

## Running the Bot

1. **Start the Bot**
   Run the following command to start the bot:

   ```bash
   python main.py
   ```

2. **Interact with the Bot**
   Once the bot is running, you can interact with it via the terminal or integrate it with a web interface.

## Project Structure

```
gpt_aadi_bot/
├── main.py            # Entry point of the application
├── utils/             # Data is store in sqlite
├── requirements.txt   # Python dependencies
├── README.md          # Project documentation
└── .env               # Environment variables
```

## Concepts Used

- **OpenAI GPT Model**: A state-of-the-art language model for natural language processing tasks.
- **Environment Variables**: Used to securely store sensitive information like API keys.
- **Virtual Environment**: Isolates project dependencies to avoid conflicts.

## Customization

You can customize the bot's behavior by modifying the logic in the `main` directory. For example:

- Add custom intents and responses.
- Integrate with external APIs for additional functionality.

## Troubleshooting

- If you encounter issues with dependencies, try running:
  ```bash
  pip install --upgrade pip
  pip install -r requirements.txt
  ```
- Ensure your OpenAI API key is valid and correctly set in the `.env` file.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## Contact

For any questions or feedback, please contact [sunnykumary029@gmail.com].
