import tkinter as tk 
import urllib.request 
import urllib.parse 
import json 
import datetime
import time

api_key= "fc58883a77d733c4baad04b12e59967c"
def time_update():
    current_time= datetime.datetime.now().strftime("%H:%M:%S")
    time_label.config(text=current_time)
    app.after(1000,time_update)

def current_weather():
    city=entry.get()
    if city == "":
        result_label.config(text="Enter City!",fg="red")
        return
    
    prms = urllib.parse.urlencode({
        "q": city,
        "appid": api_key

    })

    url = "http://api.openweathermap.org/data/2.5/weather?" + prms

    try :
        data = urllib.request.urlopen(url).read()
        info = json.loads(data)
        temp = info ["main"]["temp"] -273.15
        desc = info ["weather"][0]["description"].title()
        
        result_label.config(text=f"Today\n{round(temp,2)} °C\n{desc}",font =("Calibri", 24),fg="green")
    except:
        result_label.config(text= "There Is an Error ! Please Check City Name Again",fg="red")
def forecast_weather():
    city = entry.get()
    if city == "":
        result_label.config(text="Enter City!",fg="red")
        return
    prms= urllib.parse.urlencode (
        {
            "q" : city ,
            "appid": api_key 
        }
    )
    url = "http://api.openweathermap.org/data/2.5/forecast?" + prms
    try : 
        data=urllib.request.urlopen(url).read()
        info =json.loads(data)
        forecast_text = "5 Days Forecast:\n\n"
        for i in range (0,40,8):
            day = info ["list"][i]
            date_str=day["dt_txt"].split(" ")[0]
            date_obj= datetime.datetime.strptime(date_str,"%Y-%m-%d")
            day_name= date_obj.strftime("%A")
            
            temp = day ["main"]["temp"] -273.15
            desc = day ["weather"][0]["description"].title()
            forecast_text +=f"{day_name} {date_str}\n{round(temp,2)} °C -{desc}\n\n"
        result_label.config(text=forecast_text,fg="green")
    except :
        result_label.config(text= "There Is an Error ! Please Check City Name Again",fg="red")


app = tk.Tk()
app.title("SkyCast")
app.geometry("350x400")
app.configure(bg="white")
app.iconbitmap("Weather_37561.ico")


today =datetime.datetime.now().strftime("%A")
day_label=tk.Label(app, text= today, font=("Callibri",14),bg="white",fg="blue")
day_label.pack(pady=5)

time_label = tk.Label (app,text="",font=("Calibri",14),fg="green")
time_label.pack(pady=5)
time_update()

title =tk.Label(app, text ="SkyCast", font =("Calibri", 24), bg = "white")
title.pack (pady=10)

question= tk.Label(app , text = "Please Enter a City :",font =("Calibri", 24), bg = "white")
question.pack(pady=10)

entry =tk.Entry(app, width=25,bg= "white")
entry.pack()

frame=tk.Frame(app,bg="white")
frame.pack(pady=10)

btn_today= tk.Button (frame,text="TODAY",bg="lightgreen",command=current_weather)
btn_today.pack(side="left",padx=5)

btn_forecast= tk.Button (frame,text="5 DAYS FORECAST",bg="lightgreen",command=forecast_weather)
btn_forecast.pack(side="left",padx=5)


result_label=tk.Label(app,text="",bg="white", justify = "left")
result_label.pack()
app.mainloop()