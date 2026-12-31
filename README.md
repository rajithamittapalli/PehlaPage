# Navrupa

The Navrupa website, made with Python (Flask).

To change the phone number or email, edit the two lines near the top of `app.py`. Use a 10-digit phone number so the Call and WhatsApp buttons work.

## Try it on your computer

    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000

## Put it on PythonAnywhere

1. On the **Consoles** page, open a **Bash** console and run these lines one by one:

       git clone https://github.com/rajithamittapalli/PehlaPage.git
       mkvirtualenv --python=/usr/bin/python3.13 pehla
       pip install -r ~/PehlaPage/requirements.txt

2. On the **Web** page, click **Add a new web app**. Choose **Manual configuration**, then **Python 3.13**.
3. In the **Virtualenv** section, type `pehla` and save.
4. Click the **WSGI configuration file** link. Delete everything in it, paste these lines and save:

       import os, sys
       sys.path.insert(0, os.path.expanduser("~/PehlaPage"))
       from app import app as application

5. Go back to the **Web** page, press **Reload** and open your site address.

If Python 3.13 is not offered, use the same other version in steps 1 and 2.

## Update the site later

In a Bash console, run `cd ~/PehlaPage && git pull`, then press **Reload** on the **Web** page.

Official guide: https://help.pythonanywhere.com/pages/Flask/
