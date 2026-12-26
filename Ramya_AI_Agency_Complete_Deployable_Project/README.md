# Ramya AI Agency — Streamlit Portfolio

## Run locally
1. Install Python 3.9 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Start the website:
   `streamlit run app.py`

## Before publishing
Open `app.py` and replace these values near the top:
- `PHONE_NUMBER = "+91 XXXXXXXXXX"`
- `EMAIL_ADDRESS = "your.email@example.com"`
- `WHATSAPP_NUMBER = "91XXXXXXXXXX"` (digits only, include country code)

The portfolio concept cards are clearly labelled as demonstrations, not completed client work.

## Deploy on Streamlit Community Cloud
1. Upload this project to a GitHub repository.
2. Go to https://share.streamlit.io/
3. Select the repository and set the main file path to `app.py`.
4. Deploy.

The `images/` folder contains editable SVG visual assets for future customisation. The current design is primarily CSS-based, so it works even if you replace or remove those optional illustrations.
