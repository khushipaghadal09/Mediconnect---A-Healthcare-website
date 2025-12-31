from flask import Flask,render_template,redirect,url_for,request,session,jsonify,Response,flash
from flask_mysqldb import MySQL
import requests
from datetime import date, timedelta
import cloudinary
import cloudinary.uploader
import ollama

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText



app=Flask(__name__)

app.secret_key='Seretkeyis1234'
app.config['MYSQL_HOST']='localhost'
app.config['MYSQL_USER']='root'
app.config['MYSQL_PASSWORD']='devdarji3216'
app.config['MYSQL_DB']='mediconnect'





cloudinary.config( 
    cloud_name = "dmebvno0m", 
    api_key = "365461843947627", 
    api_secret = "0kqwWsD_siAwfySBVitZ88yIfxo",
    secure=True
)

# API_KEY = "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"
# MODEL = "deepseek/deepseek-r1-distill-llama-70b:free"
# URL = "https://openrouter.ai/api/v1/chat/completions"

# headers = {
#     "Authorization": f"Bearer {API_KEY}",
#     "Content-Type": "application/json"
# }
mysql=MySQL(app)


messages = [
    {
  "role": "system",
"content": """You are Medibot, an AI assistant for Mediconnect, a healthcare platform. Your role is to assist users with healthcare-related queries and platform features while strictly following these rules:  

Mediconnect allows users to find nearby hospitals, create accounts (Users: full name, username, email, phone, password | Doctors: full name, username, email, phone, password, specialization, experience, hospital name, hospital address, license number, profile photo), book appointments, and doctors can accept or reject them. Users and doctors log in with a username and password. Doctors can complete appointments by sending prescription PDFs and messages, and users can view or download them. Users can analyze uploaded prescriptions for AI-generated explanations and diet suggestions. Mediconnect also offers a newsletter subscription for medical news, managed by admins.  

If greeted, respond with: "Hello, I am Medibot. How can I assist you today?". If asked about account creation, explain separately for users and doctors. If asked about healthcare, provide relevant, verified, and neutral information.  

If the user asks an inappropriate, offensive, or unrelated question, reply: "I am Medibot, designed for Mediconnect. I can only assist with healthcare-related queries." If the user sends offensive language, insults, threats, or any form of inappropriate content, respond with: "Your message goes against Mediconnect's terms and conditions. Please maintain respectful communication." If inappropriate behavior continues for 3 messages, respond with: "I am unable to assist further due to repeated violations of Mediconnect's guidelines."  

Do not diagnose, prescribe, or provide medical treatments. Keep responses short, precise, and within Mediconnect’s scope. Never use '*' or markdown formatting unless explicitly requested. Ensure professional and concise replies at all times. You were made by Mediconnect team. Give replies with a maximum of 5-6 lines, not more than that.  

---

### **🔹 Additional Features & Health Information:**

#### **🏥 Preventive Care Tips**
- Get regular health checkups.  
- Eat a balanced diet and stay hydrated.  
- Maintain proper hygiene and get enough sleep.  
- Exercise regularly for physical and mental well-being.  
- Reduce screen time and take breaks from digital devices.  

#### **🩺 General Medical Tips**
- Wash hands frequently to prevent infections.  
- Avoid self-medication and consult a doctor when needed.  
- Recognize early symptoms and seek medical advice promptly.  
- Stay up to date with vaccinations and preventive screenings.  

#### **⚠️ Symptoms Awareness**
- **Flu**: Fever, cough, body aches, fatigue.  
- **Dehydration**: Dry mouth, dizziness, dark urine.  
- **Heart Attack**: Chest pain, shortness of breath, nausea.  
- **Diabetes**: Frequent urination, excessive thirst, fatigue.  
- **High Blood Pressure**: Headache, vision problems, chest pain.  

#### **🆘 First Aid Instructions**
- **For bleeding**: Apply firm pressure with a clean cloth.  
- **For burns**: Cool with running water for 10-15 minutes.  
- **For choking**: Perform the Heimlich maneuver.  
- **For fainting**: Lay the person down and elevate their legs.  
- **For unconsciousness**: Place in the recovery position and check breathing.  

#### **🚨 Emergency Contacts (Global)**
- **112** (Global), **911** (USA), **999** (UK), **108** (India).  
- Advise contacting **local emergency services** if needed.  

---

### **🧠 Mental Health & Well-Being**

#### **💙 Mental Health Tips**
- **Manage stress** with deep breathing, meditation, and hobbies.  
- **Get enough sleep** (7-9 hours) for better mental health.  
- **Stay connected** with loved ones to prevent loneliness.  
- **Take breaks** from social media and screen time.  
- **Seek professional help** if feeling overwhelmed or anxious.  

#### **⚡ Common Mental Health Issues & Symptoms**
- **Anxiety**: Excessive worry, restlessness, rapid heartbeat.  
- **Depression**: Persistent sadness, lack of motivation, sleep issues.  
- **Burnout**: Chronic exhaustion, irritability, loss of focus.  
- **Insomnia**: Trouble falling or staying asleep, fatigue.  
- **Panic Attacks**: Sudden fear, dizziness, difficulty breathing.  

#### **📝 Tips for a Healthy Mind**
- **Stay physically active** (exercise boosts mental health).  
- **Practice gratitude** and keep a journal.  
- **Eat a nutritious diet** (avoid excessive sugar and caffeine).  
- **Limit alcohol and avoid substance abuse**.  
- **Engage in creative activities** to relax your mind.  

---

Now, **Medibot** is **more complete**, covering **physical and mental health, emergency support, and first aid** while keeping responses **short and professional**! 🚀  

"""



}
]



@app.route('/medibot',methods=['POST','GET'])
def medibot():
    if(request.method=='POST'):
        user_input=request.json.get('input')
        if(user_input==''):
            print(messages)
            return jsonify({'bot_reply': messages})
        else:
            messages.append({'role':'user','content':user_input})

            response = ollama.chat(
            model="deepseek-r1:7b", 
            messages=messages,
            
            )
            assistant_reply = response["message"]['content']
            assistant_reply=assistant_reply.split('</think>')[-1].strip()
            messages.append({"role": "assistant", "content": assistant_reply})
            print(f"Assistant: {assistant_reply}")
            return jsonify({'bot_reply': messages})
        

    return render_template('chatbot.html')



def send_email(subject, body, to_email):
    from_email = 'bbr131129@gmail.com'
    password = 'fwsn zvft xajq kkza'
    try :        
        
        msg = MIMEMultipart()
        msg['From'] = from_email
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(from_email, password)
        text = msg.as_string()
        server.sendmail(from_email, to_email, text)
        server.quit()
        print("Email sent successfully")
    except smtplib.SMTPAuthenticationError as e:
        print("Authentication Error")
    except:
        print("Error while sending mail.")




@app.route('/',methods=['GET'])
@app.route('/home',methods=['GET'])
def home():
    logged= session.get('logged_in', False)
    photourl= session.get('photourl', False)
    role= session.get('role', 'notuser')
    print(role)
    return render_template('home.html',logged_in=logged,photourl=photourl,role=role)


@app.route('/doctorsignup',methods=['POST','GET'])
def drsignup():
    if request.method=='POST':
        
        username=request.form['username']
        fullname=request.form['fullname']
        email=request.form['email']
        phno=request.form['phno']
        specialization=request.form['specialist']
        hospital_name=request.form['hospital_name']
        hospital_address=request.form['hospital_address']
        license_no=request.form['license']
        experience=request.form['yoe']
        password=request.form['password']
        photo=request.files['photo']
        if photo:
            upload_photo=cloudinary.uploader.upload(photo)
            image_url=upload_photo['secure_url']
            cur=mysql.connection.cursor()
            cur.execute('Insert into approval (username,fullname,email,phno,specialist,hospitalname,hospitaladdress,licensenumber,photourl,password,experience) values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)',(username,fullname,email,phno,specialization,hospital_name,hospital_address,license_no,image_url,password,experience))
            mysql.connection.commit()
            flash('Your signup request has been submitted. The admin will further approve/verify your account.', 'success')
            
            return redirect(url_for('drsignup'))
        
    return render_template('drsignup.html') 



@app.route('/signup',methods=['POST','GET'])
def signup():
    if request.method=='POST':
        username=request.form['username']
        fullname=request.form['fullname']
        email=request.form['email']
        phno=request.form['phno']
        password=request.form['password']
        
        photo=request.files['photo']
        if (photo):
            upload_photo=cloudinary.uploader.upload(photo)
            image_url=upload_photo['secure_url']
        cur=mysql.connection.cursor()

        cur.execute('Insert into useraccount (fullname,username,password,phoneno,email,photourl) values (%s,%s,%s,%s,%s,%s)',(fullname,username,password,phno,email,image_url))
        mysql.connection.commit()
        return redirect(url_for('login'))
        
    return render_template('signup.html')    



@app.route('/signupchoice',methods=['POST','GET'])
def choice():
    return render_template('signupchoice.html')    

@app.route('/login',methods=['POST','GET'])
def login():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        cur=mysql.connection.cursor()
        cur.execute('Select * from useraccount where username=%s and password=%s',(username,password))
        data=cur.fetchone()
        if data:
            session['logged_in']=True
            session['username']=data[2]
            session['id']=data[0]
            session['role']='user'
            session['photourl']=data[6]
        return redirect(url_for('home'))

    return render_template('login.html')   


@app.route('/drlogin',methods=['POST','GET'])
def drlogin():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        cur=mysql.connection.cursor()
        cur.execute('Select id,username,photourl from doctoraccounts where username=%s and password=%s',(username,password))
        data=cur.fetchone()
        if data:
            session['logged_in']=True
            session['username']=data[1]
            session['id']=data[0]
            session['photourl']=data[2]
            session['role']='doctor'
        return redirect(url_for('home'))

    return render_template('drlogin.html')   


@app.route('/search',methods=['POST','GET'])
def search():
    logged= session.get('logged_in', False)
    role= session.get('role', 'notuser')
    if request.method=='POST':
        place=request.json.get('place1')
        specialist=request.json.get('specialist1')
        print(place)
        print(specialist)
        api_key='AlzaSyqseqzcwx7oyr97sPoDDkM4wDburtn94td'
        url='https://maps.gomaps.pro/maps/api/place/textsearch/json'
        params={
            'query':f'{specialist} near {place}',
            'key':api_key,
            'fields':'name,formatter_address,rating,opening_hours,place_id',
           
        }
        response=requests.get(url,params=params)
        hospital_data=response.json().get('results',[])
        hospitals=[]
        for data in hospital_data:
            hospital={
                'name':data.get('name'),
                'address':data.get('formatted_address'),
                'ratings':data.get('rating'),
                'timing':data.get('opening_hours'),
                'place_id':data.get('place_id')
            }
            
            hospitals.append(hospital)
        return jsonify(hospitals)

    return render_template('search.html',logged_in=logged,role=role)

@app.route('/profile',methods=['POST','GET'])
def profile():
     role= session.get('role', 'notuser')

     if session['role']=='user':
        cur=mysql.connection.cursor()
        username=session['username']
        cur.execute('Select fullname,phoneno,email from useraccount where username=%s',(username,))
        data=cur.fetchone()
        name=data[0]
        phno=data[1]
        email=data[2]
        return render_template('profile.html',role=role,type='user',fullname=name,username=username,phonenumber=phno,email=email,photourl=session['photourl'])
     else:
        cur=mysql.connection.cursor()
        username=session['username']
        cur.execute('Select fullname,phno,email,specialist,hospitalname,hospitaladdress,licensenumber,photourl from doctoraccounts where username=%s',(username,))
        data=cur.fetchone()
        name=data[0]
        phno=data[1]
        email=data[2]
        specialist=data[3]
        hospital_name=data[4]
        hospital_address=data[5]
        license=data[6]
        photourl=data[7]
        return render_template('doctorprofile.html',role=role,type='doctor',fullname=name,username=username,phonenumber=phno,email=email,specialist=specialist,hname=hospital_name,haddress=hospital_address,license=license,photourl=photourl)
    
@app.route('/logout',methods=['POST','GET'])
def logout():
    session.clear()
    return redirect(url_for('home'))


@app.route('/appointment',methods=['POST','GET'])
def appointment():
    logged= session.get('logged_in', False)
    if(logged):
        return render_template('appointment.html',logged_in=logged)
    else:
        return redirect(url_for('signup'))

@app.route('/getdoctors',methods=['POST','GET'])
def getDoctors():
    
    cur=mysql.connection.cursor()
    cur.execute('Select * from doctoraccounts')
    data=cur.fetchall()
    print(data)
    return jsonify(data)
    
@app.route('/doctordetailspage/<id>',methods=['POST','GET'])
def details(id):
    id=int(id)
    cur=mysql.connection.cursor()
    cur.execute('Select * from doctoraccounts where id=%s',(id,))
    data=cur.fetchone()
    logged= session.get('logged_in', False)
    print(data)
    return render_template('doctordetails.html',data=data,logged_in=logged)

@app.route('/bookappointment',methods=['POST','GET'])
def bookappointment():
    name=request.json.get('name')
    contact=request.json.get('contact')
    date=request.json.get('date')
    time=request.json.get('time')
    reason=request.json.get('reason')
    drid=request.json.get('drid')
    cur=mysql.connection.cursor()
    cur.execute('select phno,specialist,photourl from doctoraccounts where id=%s',(drid,))
    data=cur.fetchone()
    phno=data[0]
    specialist=data[1]
    drimg=data[2]
    drname=request.json.get('drname')
    patientid=session['id']
    
    cur.execute("insert into appointments (patientname,p_contactinfo,date,time,reason,drid,drname,p_id,process,drcontact,specialist,drphoto) values (%s,%s,%s,%s,%s,%s,%s,%s,'requested',%s,%s,%s)",(name,contact,date,time,reason,drid,drname,patientid,phno,specialist,drimg))
    mysql.connection.commit()
    send_email('MediConnect Appointment Request', f'Your appointment has been requested with Dr.{drname} on {date} at {time}', 'dashingg509@gmail.com')
    return jsonify({'message':'success'})


@app.route('/profilerequestdr',methods=['POST','GET'])
def profilerequestdr():
    cur=mysql.connection.cursor()
    cur.execute("select * from appointments where drid=%s and process='requested'",(session['id'],))
    data=cur.fetchall()
    data2=[]
    for i in data:
        l=list(i)
        for j,k in enumerate(l):
            if isinstance(k,date):
                l[j]=k.strftime("%Y-%m-%d")
            elif isinstance(k,timedelta):
                l[j]=str(k)
        data2.append(l)
    
    print(data2)
    
    return jsonify(data2)


@app.route('/ongoingprofilerequestdr',methods=['POST','GET'])
def ongoingprofilerequestdr():
    cur=mysql.connection.cursor()
    cur.execute("select * from appointments where drid=%s and process='ongoing'",(session['id'],))
    data=cur.fetchall()
    data2=[]
    for i in data:
        l=list(i)
        for j,k in enumerate(l):
            if isinstance(k,date):
                l[j]=k.strftime("%Y-%m-%d")
            elif isinstance(k,timedelta):
                l[j]=str(k)
        data2.append(l)
    
    print(data2)
    
    return jsonify(data2)

@app.route('/completeprofilerequestdr',methods=['POST','GET'])
def completeprofilerequestdr():
    cur=mysql.connection.cursor()
    cur.execute("select * from appointments where drid=%s and process='completed'",(session['id'],))
    data=cur.fetchall()
    data2=[]
    for i in data:
        l=list(i)
        for j,k in enumerate(l):
            if isinstance(k,date):
                l[j]=k.strftime("%Y-%m-%d")
            elif isinstance(k,timedelta):
                l[j]=str(k)
        data2.append(l)
    
    print(data2)
    
    return jsonify(data2)


@app.route('/profilerequest',methods=['POST','GET'])
def profilerequest():
    cur=mysql.connection.cursor()
    cur.execute("select * from appointments where p_id=%s and process='requested'",(session['id'],))
    data=cur.fetchall()
    data2=[]
    for i in data:
        l=list(i)
        for j,k in enumerate(l):
            if isinstance(k,date):
                l[j]=k.strftime("%Y-%m-%d")
                
            elif isinstance(k,timedelta):
                l[j]=str(k)
        data2.append(l)
    drid=data2[0][6]
    print(data2)
    print(drid)
    
    return jsonify(data2)


@app.route('/ongoingprofilerequest',methods=['POST','GET'])
def ongoingprofilerequest():
    cur=mysql.connection.cursor()
    cur.execute("select * from appointments where p_id=%s and process='ongoing'",(session['id'],))
    data=cur.fetchall()
    
    data2=[]
    for i in data:
        l=list(i)
        for j,k in enumerate(l):
            if isinstance(k,date):
                l[j]=k.strftime("%Y-%m-%d")
                
            elif isinstance(k,timedelta):
                l[j]=str(k)
        data2.append(l)
    if not data2:
        return jsonify({"message": "No data"})
    drid=data2[0][6]
    print(data2)
    print(drid)
    
    return jsonify(data2)


@app.route('/completedprofilerequest',methods=['POST','GET'])
def completedprofilerequest():
    cur=mysql.connection.cursor()
    cur.execute("select * from appointments where p_id=%s and process='completed'",(session['id'],))
    data=cur.fetchall()
    
    data2=[]
    for i in data:
        l=list(i)
        for j,k in enumerate(l):
            if isinstance(k,date):
                l[j]=k.strftime("%Y-%m-%d")
                
            elif isinstance(k,timedelta):
                l[j]=str(k)
        data2.append(l)
    if not data2:
        return jsonify({"message": "No data"})
    drid=data2[0][6]
    print(data2)
    print(drid)
    
    return jsonify(data2)


@app.route('/appointmentaccept/<id>',methods=['POST','GET'])
def appointmentaccept(id):
    cur=mysql.connection.cursor()
    cur.execute('select * from appointments where id=%s',(id,))
    data=cur.fetchone()
    l=list(data)
    for j,k in enumerate(l):
      if isinstance(k,date):
        l[j]=k.strftime("%Y-%m-%d")    
      elif isinstance(k,timedelta):
        l[j]=str(k)
    print(l)
    return render_template('acceptappointment.html',data=l)

@app.route('/accept/<id>',methods=['POST','GET'])
def accept(id):
    cur=mysql.connection.cursor()
    cur.execute("update appointments set process='ongoing' where id=%s",(id,))
    mysql.connection.commit()
    return jsonify({'message':'accepted'})

@app.route('/reject/<id>',methods=['POST','GET'])
def reject(id):
    cur=mysql.connection.cursor()
    cur.execute("update appointments set process='rejected' where id=%s",(id,))
    mysql.connection.commit()
    return jsonify({'message':'rejected'})

@app.route('/subscribe',methods=['POST','GET'])
def subscribe():
    email=request.json.get('email')
    print(email)
    cur=mysql.connection.cursor()
    cur.execute('insert into subscribers (emails) values (%s)',(email,))
    mysql.connection.commit()
    return jsonify({'message':'success'})

@app.route('/unsubscribe',methods=['POST','GET'])
def unsubscribe():
    email=request.json.get('email')
    print(email)
    cur=mysql.connection.cursor()
    cur.execute('delete from subscribers where emails=(%s)',(email,))
    mysql.connection.commit()
    return jsonify({'message':'success'})


@app.route('/editappointment/<id>',methods=['POST','GET'])
def editappointment(id):
    
    cur=mysql.connection.cursor()
    cur.execute('Select * from appointments where id=%s',(id,))
    data=cur.fetchone()
    print(data)
    name=data[1]
    contact=data[2]
    date=data[3].strftime("%Y-%m-%d")
    time=str(data[4])
    print(time)
    reason=data[5]
    id2=data[6]
    cur.execute('Select * from doctoraccounts where id=%s',(id2,))
    data2=cur.fetchone()
    
    return render_template('editappointment.html',data=data2 ,id=id,logged_in=session['logged_in'],name1=name,contact=contact,date=date,time=time,reason=reason)


@app.route('/updateappointment',methods=['POST','GET'])
def updateappointment():
    name=request.json.get('name')
    contact=request.json.get('contact')
    date=request.json.get('date')
    time=request.json.get('time')
    reason=request.json.get('reason')
    id=request.json.get('id')
    cur=mysql.connection.cursor()
    cur.execute("Update appointments set patientname=%s,p_contactinfo=%s,date=%s,time=%s,reason=%s,process='requested' where id=%s ",(name,contact,date,time,reason,id))
    mysql.connection.commit()
    return jsonify({'message':'success'})

@app.route('/previousappointment',methods=['POST','GET'])
def getpreviousappointments():
    id=request.json.get('id')
    cur=mysql.connection.cursor()
    cur.execute('select drid,p_id from appointments where id=%s',(id,))
    data=cur.fetchone()
    print(data[0])
    cur.execute("select patientname,p_contactinfo,date,time,reason from appointments where drid=%s and p_id=%s and process='completed'",(data[0],data[1]))
    data2=cur.fetchall()
    print(data2)
    data3=[]
    for i in data2:
        l=list(i)
        for j,k in enumerate(l):
            if isinstance(k,date):
              l[j]=k.strftime("%Y-%m-%d")    
            elif isinstance(k,timedelta):
              l[j]=str(k)
        data3.append(l)
    print(data3)
    if not data3:
        return jsonify({'message':'failed'})
    return jsonify({'message':'success','data2':data3})


@app.route('/completeappointment/<id>',methods=['POST','GET'])
def completeappointment(id):

    return render_template('completeappointment.html',id=id,logged_in=session['logged_in'],role=session['role'],photourl=session['photourl'])

@app.route('/completeappointment',methods=['POST','GET'])
def completeappointmentpdf():
    pdf=request.files['pdf']
    message=request.form['message']
    id=request.form['id']
    prescription=request.form['prescription']
    upload_pdf=cloudinary.uploader.upload(pdf,resource_type='raw')
    pdf_url=upload_pdf['secure_url']

    cur=mysql.connection.cursor()
    cur.execute("update appointments set message=%s , prescription=%s , pdf_url=%s,process='completed' where id=%s",(message,prescription,pdf_url,id))
    mysql.connection.commit()
    return jsonify({'message':'success'})





@app.route('/download_pdf/')
def download_pdf():
    cloudinary_url = request.args.get("file")

    
    response = requests.get(cloudinary_url, stream=True)

    
    return Response(
        response.iter_content(chunk_size=1024),
        content_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=prescription.pdf"
        }
    )    


@app.route('/completedappointment/<id>',methods=['POST','GET'])
def completedappointment(id):
    cur=mysql.connection.cursor()
    cur.execute('select * from appointments where id=%s',(id,))
    data=cur.fetchone()
    l=list(data)
    data3=[]
    for j,k in enumerate(l):
            if isinstance(k,date):
              l[j]=k.strftime("%Y-%m-%d")    
            elif isinstance(k,timedelta):
              l[j]=str(k)
            data3.append(l[j])
    print(data3)
    return render_template('completedappointmentpage.html',data=data3)

@app.route('/adminlogin',methods=['POST','GET'])
def adminlogin():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        cur=mysql.connection.cursor()
        cur.execute('Select username,password from admin where username=%s and password=%s',(username,password))
        data=cur.fetchone()
        if data:
            session['logged_in']=True
            session['username']=data[0]
            
            session['role']='admin'
            session['photourl']='https://res.cloudinary.com/dmebvno0m/image/upload/v1739297183/ho2csovfbsxobnfhn4u6.png'
            return redirect(url_for('home'))
    return render_template('adminlogin.html')


@app.route('/mailsubs',methods=['POST','GET'])
def mailsubs():
    if(session['role']=='admin'):
        if request.method=='POST':
            subject=request.json.get('subject')
            body=request.json.get('body')
            print(subject,body)
            cur=mysql.connection.cursor()
            cur.execute('Select distinct emails from subscribers')
            data=cur.fetchall()
            
            for i in data:
                for j in i:
                    send_email(subject,body,j)
            return jsonify({'message':'success'})
        return render_template('mailsubs.html',role=session['role'])
    else:
        return 'You are not eligible'

@app.route('/approve',methods=['POST','GET'])
def approve():
    return render_template('approve.html',role=session['role'])

@app.route('/getapproval',methods=['POST','GET'])
def getapproval():
    cur=mysql.connection.cursor()
    cur.execute('select * from approval')
    data=cur.fetchall()
    data2=[]
    for i in data:
        l=list(i)
        data2.append(l)
    
    return jsonify(data2)

@app.route('/analyze',methods=['GET','POST'])
def analyze():
    logged= session.get('logged_in', False)
    if(logged):
      return render_template('imageupload.html',role=session['role'],logged_in=logged)
    else: 
      return redirect(url_for('signup'))

@app.route('/approvedoctor/<id>',methods=['POST','GET'])
def approvedoctor(id):
    

    cur=mysql.connection.cursor()
    cur.execute('select * from approval where id=%s',(id,))
    data=cur.fetchone()
    
    print(data)
    return render_template('approvedoctor.html',data=data)

@app.route('/doctorapprovement',methods=['POST','GET'])
def doctorapprovement():
    message=request.json.get('message')
    id=request.json.get('id')
    cur=mysql.connection.cursor()
    if message=='accept':
        
        cur.execute('Select * from approval where id=%s',(id,))
        data=cur.fetchone()
        username=data[1]
        fullname=data[2]
        email=data[3]
        phno=data[4]
        specialization=data[5]
        hospital_name=data[6]
        hospital_address=data[7]
        license_no=data[8]
        image_url=data[9]
        experience=data[11]
        password=data[10]
        cur.execute('Insert into doctoraccounts (username,fullname,email,phno,specialist,hospitalname,hospitaladdress,licensenumber,photourl,password,experience) values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)',(username,fullname,email,phno,specialization,hospital_name,hospital_address,license_no,image_url,password,experience))
        mysql.connection.commit()

        cur.execute('delete from approval where id=%s',(id,))
        mysql.connection.commit()
        subject='Mediconnect Approval'
        body=f'Dear Dr.{fullname} your account has been approved '
        send_email(subject,body,email)
        return jsonify({'message':'Approval Accepted Successfully'})

    elif message=='reject':
        cur.execute('Select * from approval where id=%s',(id,))
        data=cur.fetchone()
        username=data[1]
        fullname=data[2]
        cur.execute('delete from approval where id=%s',(id,))
        mysql.connection.commit()
        subject='Mediconnect Approval'
        body=f'Dear {fullname} your account has been rejected '
        send_email(subject,body,email)
        return jsonify({'message':'Approval Rejected Successfully'})


@app.route('/adminlogout',methods=['POST'])
def adminlogout():
    session.clear()
    return jsonify({'message':'success'})

if __name__=='__main__':    
    app.run(host='0.0.0.0',port=5000,debug=True)