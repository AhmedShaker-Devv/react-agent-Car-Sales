# Car Sales ReAct Agent

An AI agent that answers car installment questions using real stock data.
Built from scratch in Python, with no frameworks, to learn how agents work.

## How it works (ReAct loop)
1. The customer asks a question in plain words (typos are OK).
2. The model picks a tool and fills in its inputs (**Action**).
3. The code runs the tool and sends the result back (**Observation**).
4. This repeats until the model has the full answer.

## Tools
- `search_stock(model, color)`: finds cars and their prices.
- `calculate_installment(price, years, bank)`: works out the monthly payment.

## Example
```
Ask: i want a white tucsan 5 years installement plans CIB bank
Action: search_stock {'color': 'white', 'model': 'Tucson'}
Observation: [{'model': 'Tucson', 'color': 'white', 'price': 1900000, 'currency': 'EGP'}]
Action: calculate_installment {'bank': 'CIB', 'price': 1900000, 'years': 5}
Observation: 53833.33
Answer: White Tucson, 1,900,000 EGP. CIB over 5 years: about 53,833 EGP/month.
```

## Run it
1. `pip install -r requirements.txt`
2. Create `.env` with `GROQ_API_KEY=your_key`
3. `python agent.py`

## Tech
Python · Groq API (gpt-oss-120b) · OpenAI SDK · tool calling

*Note: the car and bank data are made up, for learning only.*