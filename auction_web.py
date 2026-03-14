import streamlit as st

st.title("PGSS Auction Team")

colA, colB = st.columns(2)


with colA:
    st.subheader("TEAM RAHUL")

    team1 = [
    ("RAHUL (c)", "CB", 3200),
    ("MOINAK", "CMD", 6750),
    ("DEBOJEET", "GK", 750),
    ("ROHIT", "CB", 900),
    ("PROTHOM", "CF", 7450),
    ("PRITAM", "LB", 850),
    ("SOUNAK", "DMF", 50)
    ]

    for name, pos, val in team1:
        c1, c2, c3, c4 = st.columns(4)

        c1.write(name)
        c2.write(pos)

        if c3.button("Market Value", key=name):
            c4.write(val)



with colB:
    st.subheader("TEAM ARPIT")

    team2 = [
    ("ARPIT (c)", "CB", 5250),
    ("MESSI", "RW", 5000),
    ("JAYJEET", "GK", 50),
    ("MANAS", "AMF", 7500),
    ("MARI", "CMD", 50),
    ("TOSHAN", "CB", 850),
    ("AVI", "CF", 1150)
    ]

    for name, pos, val in team2:
        c1, c2, c3, c4 = st.columns(4)

        c1.write(name)
        c2.write(pos)

        if c3.button("Market Value", key=name+"2"):
            c4.write(val)