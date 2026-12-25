# flashcard-tools

Random tools to use with flashcardViewer.koplugin

## flashcardGenerator.html

> This was vibecoded!!! If that's something you want to avoid DO NOT USE this file!!!
>
> There's an alternative down under this file. 

HTML file that helps you build an import file.

Keeps all flashcards on browser ```localStorage``` until the Download button is pressed.

After downloading the ```import.txt``` file you have to put this import file on your ```koreader```folder.

On the plugin menu click "Study flashcards" and your new flashcards will be automatically imported.

## flashcardGenerator.py

The OG python script.

When downloading it is recommended to put it in a folder.

Automatically creates an “import.txt” file on the same folder as the script and appends flashcards to it. No need for a browser.

The file has to be deleted manually.

## flashcardImporter.sh

> Kindle only

Scriptlet that appends the import.txt file to the flashcard database file without needing to rely on plugin limitations (e.g.: only being able to detect import files on ```/mnt/us/koreader``` folder)

This scriptlet checks 3 locations:

- /mnt/us
- /mnt/us/documents
- /mnt/us/koreader

If any of this locations has an import.txt file it appends it to the data.csv on the flashcard plugin folder. Then proceeds to delete the import file to avoid duplicates.
