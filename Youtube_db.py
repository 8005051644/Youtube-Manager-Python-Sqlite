import sqlite3


conn=sqlite3.connect("youtube.db")
cursor=conn.cursor()
cursor.execute("""create table IF NOT EXISTS videos(id INTEGER PRIMARY KEY AUTOINCREMENT,
               name text NOT NULL,
               time text NOT NULL)""")



def list_videos():
    cursor.execute("select*from videos")
    for row in cursor.fetchall():
        print(row)

def add_video(name,time):
    cursor.execute("insert into videos (name,time) values(?,?)",(name,time))
    conn.commit()
def update_video(video_id,name,time):
    cursor.execute("update videos set name =?,time=? where id =?",(name,time,video_id))
    conn.commit()
    
def delete_video(video_id):
    cursor.execute("delete from videos where id =?",(video_id,))  
    conn.commit()
def main():
    while True:
        print("\n Youtube Manager app with DB")
        print("1. List videos")
        print("2. Add videos")
        print("3. Update videos")
        print("4. Delete videos")
        print("5. exit videos")
        choice=input("Enter your Choice: ")
        
        if choice=="1":
            list_videos()
        elif choice=="2":
            name=input("enter the name of video: ")
            time=input("enter the time of video: ")
            add_video(name,time)
        elif choice=="3":
            video_id=input("enter the video_id to be updated: ")
            name=input("enter the video to be updated: ")
            time=input("enter the video time to be updated: ")
            update_video(video_id,name,time)
        elif choice=="4":
            video_id=input("enter the video_id to be deleated: ")
            delete_video(video_id)
        elif choice =="5":
            break 
        else:
            print("Invalid choice")

    conn.close()


if __name__== "__main__":
    main()
