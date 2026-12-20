# Fog Mode: Winter Train Delay Copilot

Live train delay prediction with AI travel advice.

## AWS usage
- AWS Lambda (Python 3.12): receives the prediction from the backend
- Amazon Bedrock (Nova Lite): writes passenger advice
- Amazon CloudWatch: Lambda logs

## Flow
Frontend -> Flask backend -> AWS Lambda -> Amazon Bedrock -> advice shown on screen

## Run
cd backend
pip install -r requirements.txt
python app.py
Open frontend/index.html