import streamlit as st

st.title("📧 Email Generator")

choice = st.selectbox(
    "What type of Email do you want to write?",
    ["Leave Request", "Event Invitation", "Thankyou Email"]
)

name = st.text_input("Name of receiver")
your_name = st.text_input("Your Name")

st.subheader("📄 Sample Email")

if choice == "Leave Request":
    st.text("""
Dear {name},

I hope you are doing well.

I am writing to kindly inform you that I will need to take leave on {date} due to {reason}.
I will make sure to catch up on all missed lessons and complete any pending work.
Please let me know if there is anything important I should work on before my leave.

Thank you for your understanding.

Sincerely,  
{your_name}
""")

elif choice == "Event Invitation":
    st.text("""
Dear {name},

I hope you are doing well.

I am writing to invite you to {event}, which will be held on {date} at {location}.
This event is something we have been planning for a while, and it would mean a lot to have you join us.
We believe your presence would make the occasion even more special and enjoyable for everyone.
Please let me know if you are able to attend, and feel free to reach out if you need any more details.

Please let me know if you are unable to attend.

Sincerely,  
{your_name}
""")

elif choice == "Thankyou Email":
    st.text("""
Dear {name},

I hope you are doing well.

I am writing to sincerely thank you for {reason}.
I truly appreciate it, and it meant a lot to me.
Your help has been extremely valuable, and I am very grateful for it.
Thank you once again for your kindness and support.

Thank you once again.

Sincerely,  
{your_name}
""")

email = ""

if choice == "Leave Request":
    date = st.text_input("Date")
    reason = st.text_input("Reason")

    if st.button("Generate Email"):
        email = f"""
Dear {name},

I hope you are doing well.

I am writing to kindly inform you that I will need to take leave on {date} due to {reason}.
I will make sure to catch up on all missed lessons and complete any pending work.
Please let me know if there is anything important I should work on before my leave.

Thank you for your understanding.

Sincerely,  
{your_name}
"""

elif choice == "Event Invitation":
    event = st.text_input("Event")
    date = st.text_input("Date")
    location = st.text_input("Location")

    if st.button("Generate Email"):
        email = f"""
Dear {name},

I hope you are doing well.

I am writing to invite you to {event}, which will be held on {date} at {location}.
This event is something we have been planning for a while, and it would mean a lot to have you join us.
We believe your presence would make the occasion even more special and enjoyable for everyone.
Please let me know if you are able to attend, and feel free to reach out if you need any more details.

Please let me know if you are unable to attend.

Sincerely,  
{your_name}
"""

elif choice == "Thankyou Email":
    reason = st.text_input("Reason")

    if st.button("Generate Email"):
        email = f"""
Dear {name},

I hope you are doing well.

I am writing to sincerely thank you for {reason}.
I truly appreciate it, and it meant a lot to me.
Your help has been extremely valuable, and I am very grateful for it.
Thank you once again for your kindness and support.

Thank you once again.

Sincerely,  
{your_name}
"""

if email:
    st.subheader("📨 Generated Email")
    st.text_area("", email, height=300)