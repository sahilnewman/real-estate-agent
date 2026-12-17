# real-estate-agent

Pre-Requisite: 
	1. AWS Account 
	2. Git-hub Account
	
*STEP 1:- CLOUD SETUP*
---------------------
Instance - EC2 
Type - t2.medium, t3,micro 
AMI- Ubuntu LTS 
Storage - 25GB 
Security Group Port - SSH - 22, Custom TCP port - 8000,8051 & HTTP - 80 
Key Pair - Create New 

*STEP 2:- SOFTWARE INSTALLATION & SERVER CONFIGURATION*
------------------------------------------------------
Shell CMD- 
sudo apt update
sudo apt upgrade 
sudo apt install python3-pip -y
sudo apt install git -y
sudo apt install python3-venv -y

Check installation Status: 
python3 --version

*STEP 3:- CLONE THE CODE BASE FROM GIT HUB*
------------------------------------------- 

git clone https://github.com/sahilnewman/real-estate-agent.git

*STEP 4:- CREATE VIRTUAL ENVIRONMENT*
-------------------------------------
#change the directory to real-estate-agent. 

 cd real-estate-agent/
pwd
Output: /home/ubuntu/real-estate-agent


python3 -m venv venv
source venv/bin/activate

*STEP 5:- INSTALL DEPENDECY AND CODE CONFIGURATION*
-------------------------------------------------- 

pip install -r requirements.txt

*STEP 6:- TRAIN THE MODEL*
--------------------------
python model/train.py

*STEP 7:- CREATE FAST API FOR RESPONSE TO THE CHAT BOT*
-------------------------------------------------------

cd api
uvicorn app:app --host 0.0.0.0 --port 8000 

Navigate in Browser: http://<--public ip-->:8000/docs

CREATE API REALESTATE SERVICE 

Check the Code in git :- realestate-service.txt

*STEP 8:- RUN THE FRONTEND AGENT APPLICATION*
---------------------------------------------

CMD to execute - 
pwd 
output :- /home/ubuntu/real-estate-agent

streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0

Navigate in Browser: http://<--public ip-->:8501

CREATE APP REALESTATE-FRONTEND SERVICE

check the code in git :- realstate-frontend-service.txt

_____________________________________________________________________________________________
_____________________________________________________________________________________________
THANKS 
_____________________________________________________________________________________________
_____________________________________________________________________________________________