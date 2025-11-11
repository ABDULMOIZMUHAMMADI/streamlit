import pandas as pd
import streamlit as st

st.set_page_config("std_form",layout = "centered")
st.title("student_form")
st.write("write your name and marks")

with st.form ("Marks_form"):
    name = st.text_input("Student Name",value="")
    python = st.number_input("Enter your Python Marks out of 100",min_value = 0 , max_value = 100)
    C = st.number_input("Enter your C Marks out of 100",min_value = 0 , max_value = 100)
    R = st.number_input("Enter your R Marks out of 100",min_value = 0 , max_value = 100)
    submit= st.form_submit_button("submit")

def percentage(marks):
    return round((sum(marks)/300)*100,2)

def std_grade(pct):
    if pct>80:
        return "A"
    elif pct>70:
        return "B"
    elif pct>60:
        return "C"
    elif pct>50:
        return "D"
    else:
        return"F"

if submit:
    marks = [python, C, R]
    pct = percentage(marks)
    grade = std_grade(pct)
    st.subheader(name)
    st.write(f"Your Percentage is :{pct}" )
    st.write(f"Your Grade is :{grade}" )


df = pd.DataFrame({"Subject":["Python","C","R"],"Marks":[python,C,R]
})

st.table(df)