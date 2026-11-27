import sys
import site
import os

site.addsitedir('/var/www/skibidi/env/lib/python3.13/site-packages')

sys.path.insert(0, '/var/www/skibidi')

os.chdir('/var/www/skibidi')

os.environ['VIRTUAL_ENV'] = '/var/www/skibidi/env'
os.environ['PATH'] = '/var/www/skibidi/env/bin:' + os.environ['PATH']

from app import app as application

