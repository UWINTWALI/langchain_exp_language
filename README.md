Quick reference doc
#  LangChain Expression Language 

This serve as **reference** for building sequential chains with 
**LangChain Expression Language (LCEL)**.

## Features
- prompts.py: Central place for all of prompt
- chain.py: Builds your runnable LCEL pipeline
- utils.py: Debug helper
- main.py: Entry point to run the chain
- requirements.txt: Minimal dependencies

## Run
```bash
pip install -r requirements.txt
python main.py
````

## How It Works

1. User provides `activity` (e.g., `"play Guitar"`)
2. Chain generates a detailed `learning_plan`
3. That plan is compressed into a 1-week roadmap
4. Final result is returned
