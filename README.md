####PDF to MP3 per Page with Edge TTS#####

###Overview###

This project converts a PDF document into spoken audio files, generating
one MP3 file for each page using Microsoft Edge Text-to-Speech voices.

####Project Idea####

This script was originally created to support memorization during study
sessions.

When studying complex topics, it can be difficult to review the same
material many times during the day. By converting study material into
separate MP3 files, it becomes possible to listen to important concepts
repeatedly while doing other activities in your mobile phone.

Each generated MP3 file can be renamed using keywords related to the
topic, making it easier to organize and review specific concepts later.

Breaking the material into small audio segments makes learning more
manageable and helps reinforce memory through repetition.

------------------------------------------------------------------------

#####How It Works#####

The script performs the following steps:

1.  Opens a PDF file
2.  Extracts text from each page using pypdf
3.  Cleans the text to remove formatting artifacts such as:
    -   broken words at line endings
    -   line breaks that cause unnatural pauses
    -   multiple spaces
4.  Sends the cleaned text to Microsoft Edge Text‑to‑Speech
5.  Generates one MP3 file per page

#####Example output:#####

audio_pages/ ├─ page_001.mp3 ├─ page_002.mp3 └─ page_003.mp3

Each page becomes an independent audio file of 2 minute and 30 seconds max.

------------------------------------------------------------------------

###Requirements###

Python version: Python 3.9 or newer

Required packages: - edge-tts - pypdf

------------------------------------------------------------------------

###Installation###

Install the required libraries:

pip install edge-tts pypdf

------------------------------------------------------------------------

####List Available Voices####

To see all voices supported by Edge TTS digit:

      edge-tts –list-voices

###Example voices:###

Italian: it-IT-ElsaNeural it-IT-DiegoNeural

English: en-US-GuyNeural en-US-JennyNeural

Spanish: es-ES-AlvaroNeural es-ES-ElviraNeural

French: fr-FR-DeniseNeural

------------------------------------------------------------------------

###Basic Usage###

Run the script with a PDF file:

python read_pdf_edge.py file.pdf

Output will be saved in:

audio_pages/

------------------------------------------------------------------------

###Select a Voice Language###

To Specify a different voice Digit:

python read_pdf_edge.py file.pdf en-US-GuyNeural

Example with Spanish voice:

python read_pdf_edge.py file.pdf es-ES-AlvaroNeural

------------------------------------------------------------------------

###Change Speech Speed###

Faster:

python read_pdf_edge.py file.pdf en-US-GuyNeural “+20%”

Slower:

python read_pdf_edge.py file.pdf en-US-GuyNeural “-15%”

------------------------------------------------------------------------

#####Example Workflow#####

1.  Convert a PDF

python read_pdf_edge.py study_notes.pdf

2.  Generated files

audio_pages/ page_001.mp3 page_002.mp3 page_003.mp3

3.  Rename files with keywords

Example:

01-neural-networks.mp3 02-gradient-descent.mp3 03-backpropagation.mp3

Now you can easily review specific topics.

------------------------------------------------------------------------

Project Structure

pdf-to-mp3-edge/ │ ├─ read_pdf_edge.py ├─ README.md ├─ example.pdf └─
audio_pages/

------------------------------------------------------------------------

Possible Use Cases

This tool can be useful for:

-   studying technical material
-   language learning
-   reviewing notes
-   creating audio summaries
-   accessibility for reading long documents

------------------------------------------------------------------------

License

This project is open source and free to use.
