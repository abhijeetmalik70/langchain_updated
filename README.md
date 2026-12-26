# LangChain Groq agent

Install dependencies into your virtual environment:

```sh
python -m pip install -r requirements.txt
```

Add `GROQ_API_KEY=your-key` to `.env`. Optionally set `GROQ_MODEL` to a
Groq chat model; the default is `openai/gpt-oss-20b`.

```sh
.venv/bin/python main.py "Explain LangChain in one sentence."
```

Open `langchainupdated.ipynb` with the `.venv` Python kernel and run all cells
for the notebook version. The weather tool is a demo and has no live weather
data source; it explicitly reports that limitation.
# langchain_updated
