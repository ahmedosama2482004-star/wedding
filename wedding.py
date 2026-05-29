import streamlit as st
import datetime
import time

# إعدادات الصفحة الأساسية
st.set_page_config(
    page_title="دعوة حفل زفاف أحمد وآيات",
    page_icon="💍",
    layout="centered"
)

# تخصيص المظهر والألوان باستخدام CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Amiri:ital@0;1&family=Cairo:wght@400;700&display=swap');
    
    /* تغيير الخطوط والخلفية */
    .main {
        background-color: #fdfbf7;
        font-family: 'Cairo', sans-serif;
        text-align: center;
        direction: rtl;
    }
    
    .bismillah {
        font-family: 'Amiri', serif;
        font-size: 28px;
        color: #8a6d43;
        margin-bottom: 20px;
    }
    
    .names {
        font-family: 'Amiri', serif;
        font-size: 50px;
        font-weight: bold;
        color: #aa8c5e;
        margin: 20px 0;
    }
    
    .heart {
        color: #d9534f;
    }
    
    .details {
        font-size: 20px;
        color: #555555;
        line-height: 1.8;
        margin: 30px 0;
    }
    
    .card-box {
        background-color: #ffffff;
        border: 2px solid #e8dbc5;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 10px 25px rgba(184, 150, 111, 0.15);
    }
    
    .countdown-title {
        font-size: 22px;
        color: #8a6d43;
        margin-top: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# بداية كرت الدعوة
st.markdown('<div class="card-box">', unsafe_allow_html=True)

st.markdown('<div class="bismillah">بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ</div>', unsafe_allow_html=True)
st.write("✨ يَسُرّنا دَعْوَتُكُمْ لِحُضُورِ حَفْلِ زِفَافِ ✨")

# أسماء العروسين
st.markdown('<div class="names">أحمد <span class="heart">♥</span> آيات</div>', unsafe_allow_html=True)

# نص الدعوة
st.markdown("""
<div class="details">
    "وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُم مِّنْ أَنفُسِكُمْ أَزْوَاجًا لِّتَسْكُنُوا إِلَيْهَا وَجَعَلَ بَيْنَكُم مَّوَدَّةً وَرَحْمَةً"<br><br>
    تكتمل فرحتنا بمشاركتكم لنا لحظات العمر السعيدة،<br>
    ونتشرف بدعوتكم لحضور حفل زفافنا البهيج.
</div>
""", unsafe_allow_html=True)

st.divider()

# تفاصيل الموعد والمكان
st.subheader("📅 موعدنا:")
wedding_date = datetime.date(2029, 9, 9)  # حدد تاريخ الفرح هنا (السنة، الشهر، اليوم)
st.info(f"يوم السبت، الموافق {wedding_date.strftime('%Y-%m-%d')}")

st.subheader("📍 المكان:")
st.success("قاعة الفيروز الملكية - فندق هيلتون")

# حساب العداد التنازلي للأيام المتبقية
today = datetime.date.today()
days_left = (wedding_date - today).days

st.markdown('<div class="countdown-title">⏳ المتبقي على الفرحة:</div>', unsafe_allow_html=True)
if days_left > 0:
    st.metric(label="", value=f"{days_left} يوم")
elif days_left == 0:
    st.balloons()
    st.subheader("🎉 اليوم هو اليوم المنتظر! أهلاً بكم!")
else:
    st.write("مبارك للعروسين! جمع الله بينهما في خير.")

# زر تفاعلي لتأكيد الحضور (RSVP)
st.markdown("<br>", unsafe_allow_html=True)
if st.button("اضغط هنا لتأكيد حضورك والترحيب بالعروسين 🥂"):
    st.balloons()
    st.toast("شكرًا لك! ننتظر تشريفك لنا بفارغ الصبر.")

st.markdown('</div>', unsafe_allow_html=True)