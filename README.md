# Autocomplete Trie

An efficient implementation of the **Trie (Prefix Tree)** data structure in Python, designed to support fast word insertion, search, prefix matching, and autocomplete suggestions.  
This project demonstrates how Tries can be used to build search bars, spell-checkers, and predictive text systems.

---

## 📂 Project Structure

# autocomplete-trie/ │ ├── main.py        
 # Entry point with demo examples ├── trie.py
 # Trie class implementation ├── trie_node.py    # TrieNode class definition └── pycache/    
 # Auto-generated cache file


---

## 📝 Overview

The **Autocomplete Trie** project is a hands-on demonstration of how prefix trees work in practice.  
- Each word is stored character by character in a branching structure.  
- Searching and prefix matching are performed in **O(length of word)** time.  
- Autocomplete suggestions are generated using **DFS traversal** from the prefix node.  

This project is ideal for:
- 📚 Students learning **Data Structures & Algorithms**
- 💻 Developers building **search/autocomplete features**
- 🎯 Recruiters evaluating clean, modular Python code

---

## 🚀 Features
- Insert words into the Trie
- Search for complete words
- Check if a prefix exists
- Generate autocomplete suggestions

---

## ⚡ Usage

Clone the repository:
```bash
git clone https://github.com/Codeomii/autocomplete-trie.git
cd autocomplete-trie

Run the project:- 
python main.py

🔍 Example Output:- 

Search 'app': True
Search 'appl': False
StartsWith 'ap': True
Autocomplete 'ap': ['app', 'apple', 'application', 'apt']
Autocomplete 'ba': ['bat', 'ball', 'banana']

📖 Dry Run Example
- Insert "apple" → root → 'a' → 'p' → 'p' → 'l' → 'e' → mark end.
- Insert "app" → already 'a' → 'p' → 'p' exist → mark end.
- Autocomplete "ap" → DFS traversal finds: 
['app', 'apple', 'application', 'apt']
