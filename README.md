# Steam Smart Buy

My app helps gamers on a budget decide which Steam game to buy by comparing games based on their budget, favorite genre, current deals, and reviews.

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

## Live Web Application

Try Steam Smart Buy online:

[Launch Steam Smart Buy](https://steam-smart-buy.streamlit.app)

The application is deployed using Streamlit Community Cloud.

## Problem

There are so many games on Steam, and it can be very hard to decide which ones are worth buying. My app helps gamers find games that they can afford with good reviews and deals so they don't waste their money.

## What it does

My app answers three questions:

1. **Genre and Budget:** Which highly rated games match the gamer's favorite genre and budget?
2. **Deals:** Which games currently have the best available prices and savings compared to the dataset prices?
3. **Reviews:** Which games have at least 10,000 reviews so we know a lot of people have played and rated them?

## Data

The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This project uses `steam_games.csv`, which contains 1,000 of the most reviewed games.

## Built with

- Python
- pandas
- Google Colab
- CheapShark API
- ipywidgets
- GitHub
- Streamlit
- Streamlit Community Cloud

## How to run it

1. Open steam_smart_buy.ipynb in Google Colab.
2. The dataset automatically loads from GitHub.
3. Run all notebook cells in order.
4. Select a game genre from the dropdown menu.
5. Choose a max budget using the slider.
6. Click "Find My Games".
7. View the recommended games, prices, and estimated savings.

An internet connection is required to retrieve prices from CheapShark.

## Example output

Example search: Action games with a $20 budget.

Game

Dataset Price

Lowest Price

Estimated Savings

Katana ZERO

$14.99

$8.99

40%

Vampire Survivors

$4.99

$4.99

0%

Pizza Tower

$19.99

$19.99

0%

People Playground

$9.99

$9.99

0%

These results are from a previous notebook run. Prices may change over time.
## AI Use Disclosure

AI used: Yes.

Tools used: ChatGPT.

What I asked AI for: Help troubleshooting errors, integrating the CheapShark API, and building the interactive interface.

What I changed or fixed: I Changed all code to work after suggestions from Chatgpt.

What I designed and wrote myself: I did it all myself with only suggestions and troubleshooting errors through ChatGpt

I understand every line of code I am submitting: Yes

## Author

Carson Williams
