from contact_page.tui import ContactsApp
from contact_page.database import Database

def main():
    app = ContactsApp(db=Database())
    app.run()

if __name__ == "__main__":
    main()