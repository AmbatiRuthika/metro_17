import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import image
from gtts import gTTs
import base64


def generate_qr(data):
    qr = qrcode.qrcode(version=1,box_size=10,border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img=qr.make_image(fill_color="black",back_color="white")
    return img
#STREAMLIT UI
st.set_page_config(page_tittle="Metro Ticket Booking",page_icon="Train")
st.tittle(" Train Metro Ticket Booking System With QR code + Auto Voice")
stations = ["Ameerpet","Miyapur","LB Nagar","KPHB","JNTU"]
name = st.selectbox("source station",stations)
destination=st.number_input("NUmber of Tickets",min_values=1,value=1)
price_per_ticket=30
total_amount = no_tickets * price_per_ticket
st.info(f"$ Total Amount: {total-amount}")
#BOOKING BUTTON
if name.strip("Book Ticket"):
    st.error("please enter passenger name.")
elif source == destination:
    st.error("source and destination cannot be the same")
else:
    #Generate booking ID
    booking_id = str(uuid.uuid())[:8]
    #QR CODE GENERATION
    qr_data=(
        f"BookingID:{booking_id}\n"
                    f"Name: {name}\nFrom: {source}\nTo: {destination}\n Tickets:{no_tickets}"
        )
    qr_img = generate_qr(qr_data)

    buf = BytesIO()
    qr_img.save(buf,format="PNG")
    qr_bytes = buf.getvalue()


    st.success("Ticket Booked Successfully!")

    st.write("### Ticket Details")
    st.write(f"**Booking ID:**{booking_id}")
    st.write("**Passenger:**{name}")
    st.write("**From:**{source}")
    st.write("**To:**{destination}")
    st.write("**Tickets:**{no_tickets}")
    st.write("**Amount paid:**{total_amount}")
    st.image(qr_bytes,Width=250)
            
