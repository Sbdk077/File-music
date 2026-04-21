import tkinter as tk
import customtkinter as ctk
import time as t
import random as r
import os
from tinytag import TinyTag
from pygame import mixer
from PIL import Image
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

mixer.init()

if not(os.path.isdir("./music")): os.mkdir("./music")

music_list=[]
selected_song_name=""
selected_song_index=0
paused=False
volume=100
running=False
quitting=False
repeating=False

def open_music_folder():
    os.startfile(os.path.abspath("./music"))

def check_checkmark_repeat():
    global repeating
    repeating=rpValue.get()=="on"; print(repeating)

def set_volume_from_slider(value):
    global volume,volumeLabel
    volume=float(value//1)/100
    mixer.music.set_volume(volume)
    volumeLabel.configure(text=f"{int((volume*100))}%")

def refresh_music_list(notify:bool):
    global selected_song_index,music_list
    music_list=[]
    selected_song_index=0
    for _ in os.listdir("./music"):
        if _.endswith(".mp3"):
            music_list.append(_)
    if notify: tk.messagebox.showinfo("Уведомление",message=f"Список треков обновлён до {music_list}")

def select_new_song(random:bool,next:bool):
    global selectedSongLabel,selected_song_index,selected_song_name,running
    if quitting: return
    running=False
    if random:
        slct=r.choice(music_list)
        selected_song_index=music_list.index(slct)
        fl = TinyTag.get(f"./music/{slct}")
        selected_song_name=f"{fl.artist} - {fl.title}"
        selectedSongLabel.configure(text=selected_song_name)
        selectedSongLabel.configure(font=("Roboto", max(12, int(selectedSongLabel["width"] / 15)) , "bold"))
        root.title(f"File music : {selected_song_name}")
        root.update()
    else:
        if next:selected_song_index+=1;
        else: selected_song_index-=1;
        if selected_song_index>=len(music_list): selected_song_index=0
        if selected_song_index<0: selected_song_index=len(music_list)-1
        slct=music_list[selected_song_index]
        fl = TinyTag.get(f"./music/{slct}")
        selected_song_name=f"{fl.artist} - {fl.title}"
        selectedSongLabel.configure(text=selected_song_name)
        selectedSongLabel.configure(font=("Roboto", max(12, int(selectedSongLabel["width"] / 15)) , "bold"))
        root.title(f"File music : {selected_song_name}")
        root.update()
    play_selected_music()

def play_selected_music():
    global running
    if quitting: return
    mixer.music.stop()
    mixer.music.load(f"./music/{music_list[selected_song_index]}")
    mixer.music.play()
    running = True
    while running:
        root.update()
        t.sleep(0.01)
        if paused: continue
        if not(mixer.music.get_busy()):
            if not(repeating):select_new_song(False,True)
            else: play_selected_music()
            running = False

def psups():
    global paused,psupsbtn
    paused=not(paused)
    if paused: mixer.music.pause(); psupsbtn.configure(text="►")
    else: mixer.music.unpause(); psupsbtn.configure(text="||")

def exitP():
    global running,quitting
    quitting=True
    running=False
    mixer.music.stop()
    root.destroy()

BG_COLOR="#91460d"
FG_COLOR="#ff8f2e"
FG_COLOR1="#cc7325"
FG_COLOR2="#99561c"
HOVER_COLOR="#ad5e1a"
TEXT_COLOR="#000000"
TEXT_FONT12=("Roboto", 12, "bold")
TEXT_FONT24=("Roboto", 24, "bold")
TEXT_FONT36=("Roboto", 36, "bold")

root=tk.Tk()
root.geometry("400x550")
root.title("File music - none")
root.resizable(0,0)
root.config(bg=BG_COLOR)
root.protocol("WM_DELETE_WINDOW",exitP)
root.iconphoto(False,tk.PhotoImage(file=resource_path("icon.png")))

rpValue=ctk.StringVar(value="off")

refreshBtn = ctk.CTkButton(master=root, text="Перезагрузить список", width=10, height=25, corner_radius=30, fg_color=FG_COLOR, hover_color=HOVER_COLOR, text_color=TEXT_COLOR,font=TEXT_FONT12,command=lambda:refresh_music_list(True))
refreshBtn.place(relx=0.5, rely=0.7, anchor="center")

nextBtn = ctk.CTkButton(master=root, text="→", width=25, height=25, corner_radius=30, fg_color=FG_COLOR, hover_color=HOVER_COLOR, text_color=TEXT_COLOR,font=TEXT_FONT24,command=lambda:select_new_song(False,True))
nextBtn.place(relx=0.7, rely=0.6, anchor="center")

pervBtn = ctk.CTkButton(master=root, text="←", width=25, height=25, corner_radius=30, fg_color=FG_COLOR, hover_color=HOVER_COLOR, text_color=TEXT_COLOR,font=TEXT_FONT24,command=lambda:select_new_song(False,False))
pervBtn.place(relx=0.3, rely=0.6, anchor="center")

psupsbtn = ctk.CTkButton(master=root, text="||", width=25, height=25, corner_radius=30, fg_color=FG_COLOR, hover_color=HOVER_COLOR, text_color=TEXT_COLOR,font=TEXT_FONT24,command=psups)
psupsbtn.place(relx=0.5, rely=0.6, anchor="center")

songFrame=ctk.CTkFrame(master=root,width=300,height=100,corner_radius=30,fg_color=FG_COLOR)
songFrame.place(relx=0.5, rely=0.5, anchor="center")

selectedSongLabel=ctk.CTkLabel(master=songFrame,width=150,height=50,corner_radius=30,fg_color=FG_COLOR,text_color=TEXT_COLOR,text="none",font=TEXT_FONT24)
selectedSongLabel.place(relx=0.5, rely=0.5, anchor="center")

volumeSlider=ctk.CTkSlider(master=root,from_=0,to=100,command=set_volume_from_slider,width=300,height=25,corner_radius=30,button_color=FG_COLOR,button_hover_color=HOVER_COLOR,fg_color=FG_COLOR2,progress_color=FG_COLOR1)
volumeSlider.place(relx=0.5, rely=0.4, anchor="center")

volumeLabel=ctk.CTkLabel(master=root,width=50,height=25,corner_radius=30,text_color=TEXT_COLOR,text="100%",font=TEXT_FONT24)
volumeLabel.place(relx=0.5, rely=0.35, anchor="center")

openFolderButton=ctk.CTkButton(master=root, text="Открыть папку с музыкой", width=10, height=25, corner_radius=30, fg_color=FG_COLOR, hover_color=HOVER_COLOR, text_color=TEXT_COLOR,font=TEXT_FONT12,command=open_music_folder)
openFolderButton.place(relx=0.5, rely=0.75, anchor="center")

repeatingCheckBox=ctk.CTkCheckBox(master=root,width=100,height=50,corner_radius=30,checkmark_color=FG_COLOR2,text_color=TEXT_COLOR,font=TEXT_FONT24,hover_color=HOVER_COLOR,border_color=FG_COLOR1,fg_color=FG_COLOR,text="Оставаться на одном треке",onvalue="on",offvalue="off",command=check_checkmark_repeat,variable=rpValue)
repeatingCheckBox.place(relx=0.5, rely=0.85, anchor="center")

pillImg=Image.open(resource_path("icon.png"))
ctkImg=ctk.CTkImage(light_image=pillImg,dark_image=pillImg,size=(192,138))
iconLabel=ctk.CTkLabel(master=root,image=ctkImg,text="")
iconLabel.place(relx=0.5, rely=0.15, anchor="center")

refresh_music_list(False)
select_new_song(True,False)
play_selected_music()

root.mainloop()