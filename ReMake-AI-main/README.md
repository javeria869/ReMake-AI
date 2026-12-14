# ReMake AI
Detects a material from a photo and recommends DIY projects.

## Run
    pip install -r requirements.txt
    streamlit run streamlit_app.py

## Model
Transfer-learning image classifier with 7 classes: cardboard, fabric_textiles, glass, metal, paper, plastic, trash.
Predictions below 0.50 confidence need manual selection.

## Scores
- Compatibility = matched required materials / total required materials x 100
- Eco-Score = reused materials / (reused materials + new supplies) x 100

## Data sources
TODO: list each dataset, its link and licence.
