from database import Database
from gui import launch_app
 
 
def main():
    db = Database()
 
    db.register("ahmed", "1234") 
    db.register("sara", "0000")
    db.register("ali", "1111")
    # Launch the GUI
    launch_app(db)
 
 
if __name__ == "__main__":
    main()