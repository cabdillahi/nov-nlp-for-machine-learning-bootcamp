# Cabdillahi — NLP Bootcamp Submissions

GitHub username folder for assignment submissions.

## Folder layout

```text
submissions/cabdillahi/
├── assignment-01/   → answers.md
├── assignment-02/   → answers.md, preprocessing_practice.py, output.txt
├── assignment-03/   → answers.md, vectorization_practice.py, output.txt
├── assignment-04/   → answers.md, data_processing_practice.py, classification_practice.py, output.txt
├── assignment-05/   → answers.md, word_embeddings_practice.py, output.txt
├── assignment-06/   → answers.md, data_processing_practice.py, regression_practice.py, output.txt
└── final_project/   → README.md (link to your own project repo only)
```

## How to push one assignment at a time

Work only inside your folder. After you finish an assignment:

```powershell
git checkout -b cabdillahi-assignment-01   # use 02, 03, ... for later ones
git add submissions/cabdillahi/assignment-01
git commit -m "Complete Assignment 01"
git push -u origin cabdillahi-assignment-01
```

Then open a pull request titled: `Assignment Submission - cabdillahi`
