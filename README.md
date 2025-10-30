\# 🧙‍♂️ StoryMode



\*\*StoryMode\*\* is a fun, interactive Python Mad Libs–style game that lets you create your own stories!  

It reads a story template (`story.txt`) containing placeholders (like `<noun>`, `<adjective>`, `<place>`) and prompts you to fill them in with your own words — producing a personalized story at the end.



---



\## 🗂️ Project Files



| File | Description |

|------|--------------|

| `StoryMode.py` | Main Python program that reads the template and fills in user inputs |

| `story.txt` | Story template file with placeholders |

| `README.md` | Project documentation file (this file) |



---



\## 🧩 How It Works



1\. The program reads `story.txt`.

2\. Every word in `<angle brackets>` becomes a prompt.

3\. You enter words for each prompt.

4\. It replaces the placeholders and prints your complete story!



---



\## 💻 Example `story.txt`



In the <adjective1> land of <place>, a <animal> was feeling <emotion>. The <animal> had lost its <object>.



Suddenly, a <character> appeared. 'I will help you find your <object>,' they said.



Together, they journeyed through <terrain> and faced the <weather\_condition>. Finally, they found the <object> in a <place2>. The <animal> was so <emotion2> and thanked the <character>. They lived <adverb> ever after.



---



\## 🚀 How to Run



1\. Make sure you have \*\*Python 3.8+\*\* installed.

2\. Keep `madlibs.py` and `story.txt` in the same folder.

3\. Open your terminal or command prompt.

4\. Navigate to that folder and run:

&nbsp;  ```bash

&nbsp;  python madlibs.py

5.Enter words when prompted — and enjoy your story!

🧠 Example Run

Enter a word for <adjective1>: magical

Enter a word for <place>: forest

Enter a word for <animal>: rabbit

Enter a word for <emotion>: sad

Enter a word for <object>: hat

Enter a word for <character>: fairy

Enter a word for <terrain>: mountains

Enter a word for <weather\_condition>: storm

Enter a word for <place2>: cave

Enter a word for <emotion2>: happy

Enter a word for <adverb>: peacefully





Output:

In the magical land of forest, a rabbit was feeling sad. The rabbit had lost its hat.



Suddenly, a fairy appeared. 'I will help you find your hat,' they said.



Together, they journeyed through mountains and faced the storm. Finally, they found the hat in a cave. The rabbit was so happy and thanked the fairy. They lived peacefully ever after.



⚙️ Technologies Used



Python 3



Regular Expressions (re)



File handling with pathlib



💡 Customization



You can create new story templates by editing story.txt or making new ones with different placeholders (like <name>, <color>, <verb>).



📄 License



This project is open-source under the MIT License — feel free to use and modify it!



👨‍💻 Author



Saud Ghadiali

Created as a fun Python mini-project for practice and creativity.



---



\## 📁 Folder Structure



StoryMode/

│

├── storymode.py

├── story.txt

└── README.md



