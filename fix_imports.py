#!/usr/bin/env python3
"""
Script to fix the imports in the Jupyter notebook to use langchain-community
"""

import json

# Read the notebook
with open('pineconevectordb.ipynb', 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# Find and fix cell 7 (imports cell)
for cell in notebook['cells']:
    if cell['cell_type'] == 'code' and 'source' in cell:
        source = ''.join(cell['source'])

        # Fix the imports in cell with the old langchain imports
        if 'from langchain.document_loaders import PyPDFDirectoryLoader' in source:
            print("Found the imports cell, updating...")
            cell['source'] = [
                "from langchain_community.document_loaders import PyPDFDirectoryLoader\n",
                "from langchain.text_splitter import RecursiveCharacterTextSplitter\n",
                "from langchain_community.embeddings import OpenAIEmbeddings\n",
                "from langchain_community.llms import OpenAI\n",
                "from langchain_community.vectorstores import Pinecone as LangchainPinecone\n",
                "from langchain.chains import RetrievalQA\n",
                "from langchain.prompts import PromptTemplate\n",
                "import os"
            ]
            print("Updated imports!")

# Save the fixed notebook
with open('pineconevectordb.ipynb', 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1)

print("Notebook has been updated!")
