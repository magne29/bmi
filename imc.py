import streamlit as st
st.title('welcome to tme BMI  Calculator')
weight = st.number_input('entrer you weight in kg')
status=st.radio('select you height format:',('cms','meters','feet'))
try:
    if  status =='cms':
       height= st.number_input('centimeters')
       bmi = weight /((height/100)**2)
    elif  status== 'meters':
         height =st.number_input('meters') 
         bmi=weight/((height)**2)
    else:
         height= st.number_input('feet')
         bmi = weight/((height/3.28)**2)  
except:
       st.markdown ('zerro division error') 
if(st.button('calaculate BMI')) :
    st.write('your bmi index is{}'.format(round(bmi)))
      
    if bmi<16:
        print('you are extremely underweight')
    elif bmi<30 :
        print('you are overweight')
    else  :
         print ('YOU ARE extremely overweight')   
   
    
         