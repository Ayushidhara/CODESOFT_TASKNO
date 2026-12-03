# CodSoft Artificial Intelligence Internship Portfolio

A collection of five independent Python projects prepared for the CodSoft AI
Internship. Each task has its own folder, source code, dependencies, and
project-specific README; the projects do not share an application or runtime.

## Projects

| Task | Project | Main technologies | Start here |
|---|---|---|---|
| 1 | Rule-Based Chatbot | Python, regular expressions, text normalization | [Task_1_Chatbot](Task_1_Chatbot/README.md) |
| 2 | Tic-Tac-Toe AI | Python, Tkinter, Minimax | [Task_2_Tic_Tac_Toe](Task_2_Tic_Tac_Toe/README.md) |
| 3 | Image Captioning | Python, PyTorch, Transformers, BLIP | [Task_3_Image_Captioning](Task_3_Image_Captioning/README.md) |
| 4 | Movie Recommendation System | Python, Pandas, TF-IDF, cosine similarity | [Task_4_Movie_Recommendation](Task_4_Movie_Recommendation/README.md) |
| 5 | Face Detection and Recognition | Python, OpenCV, Haar Cascade, LBPH | [Task_5_Face_Recognition](Task_5_Face_Recognition/README.md) |

## Getting started (Windows / VS Code)

1. Install Python 3.10 or 3.11 and Git. During Python setup, enable **Add
   python.exe to PATH**.
2. Open this repository folder in VS Code and install the Microsoft Python
   extension.
3. Open a PowerShell terminal. For a task, change into its folder and create a
   separate virtual environment:

   ```powershell
   cd .\Task_1_Chatbot
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   python chatbot.py
   ```

   Use that task's README for its exact command and any optional setup. If
   PowerShell blocks activation, use `.\.venv\Scripts\python.exe` directly or
   change the current-user execution policy only if permitted by your device
   administrator.
4. Repeat with a different `.venv` for each task. This prevents incompatible
   dependencies from being mixed. Never install all task requirements into
   one environment.

Task 1, 2, and 4 need no internet connection after Python dependencies are
available. Task 3 downloads pretrained BLIP model files on its first run.
Task 5 needs a webcam for capture/live recognition; the supplied scripts can
also process image files. See each project README for limitations and
troubleshooting.

## Repository layout

```text
CODSOFT_TASKSNO/
├── Task_1_Chatbot/
├── Task_2_Tic_Tac_Toe/
├── Task_3_Image_Captioning/
├── Task_4_Movie_Recommendation/
├── Task_5_Face_Recognition/
├── docs/
└── README.md
```

## Testing and screenshots

Run the lightweight, offline checks from the repository root:

```powershell
py -3.11 -m unittest discover -s . -p "test_*.py" -v
```

Task-specific test and manual-check instructions are in [docs/TESTING.md](docs/TESTING.md).
No screenshots are claimed as included: capture genuine screenshots while
running each project, then add them under that task's `screenshots` folder.
See [docs/SCREENSHOTS.md](docs/SCREENSHOTS.md) for a checklist and naming
convention.

## Demonstrations and viva preparation

- [Project demonstration video scripts](docs/VIDEO_SCRIPTS.md)
- [Internship viva questions and answers](docs/VIVA_QUESTIONS.md)
- [GitHub upload instructions](docs/GITHUB_UPLOAD.md)

## Important notes

- The movie CSV is a small illustrative dataset, not an official ratings
  benchmark. Recommendations depend on the metadata in that file.
- Image captioning requires downloading pretrained BLIP weights from Hugging
  Face on first use; review the model's license and usage conditions.
- Face recognition is a classroom demonstration using LBPH, not a secure
  identity-verification system. Use only faces and images you have permission
  to process. Recognition quality depends on lighting, camera, and training
  examples.
- This is a portfolio starter and does not claim affiliation or endorsement by
  CodSoft.

## License

Project source is provided for educational use. Third-party libraries and
pretrained model weights remain subject to their own licenses and terms.
