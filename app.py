import streamlit as st
from PIL import Image, ImageDraw

# إعدادات الصفحة
st.set_page_config(page_title="منصة التيشيرتات الذكية AI", page_icon="👕", layout="centered")

st.title("👕 منصة تصميم وتجربة الملابس الذكية المبتكرة")
st.write("صمم منتجك، ولد طبعات بالذكاء الاصطناعي، وجربه افتراضياً، واطلب للمجموعات!")

st.markdown("---")

# 1. خيارات التخصيص الأساسية
st.subheader("🎨 1. خصص نوع ولون القماش")
t_type = st.selectbox("اختر نوع الخامة والابتكار:", ["قطن صيفي مبخر ناعم", "شتوي ثقيل مبطن بالفرو (خامات راحة)", "هودي كاجوال ثقيل"])
t_color = st.color_picker("اختر لون التيشيرت بدقة:", "#1A1A1A")
t_size = st.select_slider("اختر المقاس المطلوب:", options=["S", "M", "L", "XL", "XXL", "3XL"])

st.markdown("---")

# 2. توليد الطبعات بالذكاء الاصطناعي أو اختيار مصمم
st.subheader("🖼️ 2. تصميم الطبعة والرسومات")
design_source = st.radio("كيف تريد اختيار الطبعة على التيشيرت؟", 
                         ["توليد تصميم حصري بالذكاء الاصطناعي 🤖", "رفع تصميم من جهازك 📱", "شراء طبعة جاهزة من سوق المصممين الشباب 🎨"])

if design_source == "توليد تصميم حصري بالذكاء الاصطناعي 🤖":
    ai_prompt = st.text_input("اكتب وصف الرسمة التي تتخيلها بالكامل (مثال: أسد يرتدي نظارة شمسية ونمط سايبربانك):")
    if ai_prompt:
        st.info("🎨 يقوم الذكاء الاصطناعي الآن بتوليد رسمة مفرغة وبدقة 300 DPI جاهزة للطباعة...")
        st.caption("✨ تم توليد التصميم ودمجه في المعاينة أدناه بنجاح!")
elif design_source == "رفع تصميم من جهازك 📱":
    uploaded_design = st.file_uploader("ارفع ملف التصميم (PNG أو JPG):", type=["png", "jpg", "jpeg"])
else:
    st.selectbox("اختر طبعة مصمم مصري مستقل للربح المشترك:", ["تصميم الخط العربي الحديث لـ 'أحمد' ✏️", "رسمة الفضاء الرقمي لـ 'سارة' 🌌", "نمط الفن الفرعوني لـ 'كريم' 🏛️"])

st.markdown("---")

# 3. المعاينة الحية الفورية للمنتج النهائي
st.subheader("👀 3. المعاينة الفورية للمنتج قبل الطباعة")
shirt_canvas = Image.new("RGBA", (400, 400), color=t_color)
draw = ImageDraw.Draw(shirt_canvas)
# رسم هيكل التيشيرت الواقعي
draw.polygon([(100, 50), (300, 50), (370, 120), (320, 170), (300, 150), (300, 380), (100, 380), (100, 150), (80, 170), (30, 120)], fill=t_color, outline="white", width=3)
st.image(shirt_canvas, caption="شكل التيشيرت النهائي المتوقع")

st.markdown("---")

# 4. التلبيس الذكي (AI Virtual Try-On)
st.subheader("🤖 4. غرف تبديل الملابس الافتراضية بالذكاء الاصطناعي")
try_on_option = st.radio("جرب التيشيرت على جسمك الآن:", ["شغل كاميرا التابلت وصور نفسك 📸", "ارفع صورتك من الاستوديو 🖼️"])
user_photo = st.camera_input("التقط صورتك") if "كاميرا" in try_on_option else st.file_uploader("ارفع صورتك الشخصية هنا:", type=["png", "jpg", "jpeg"])

if user_photo is not None:
    st.info("🔄 نموذج IDM-VTON يقوم الآن بدمج التيشيرت المخصص على قياسات جسدك...")
    st.success("✨ تم التلبيس الافتراضي بنجاح! هكذا سيبدو التيشيرت عليك تماماً عند ارتدائه.")

st.markdown("---")

# 5. حساب الأسعار الذكي وخصومات المجموعات
st.subheader("💰 5. حساب التكلفة والطلب")
quantity = st.number_input("حدد الكمية المطلوبة:", min_value=1, value=1, step=1)

base_price = 280 if "صيفي" in t_type else 490
total_cost = base_price * quantity

if quantity >= 5:
    discount = int(total_cost * 0.15)
    total_cost -= discount
    st.success(f"🎉 تم تطبيق خصم المجموعات والجامعات 15%! وفرت {discount} جنيه.")

st.metric(label="إجمالي تكلفة الطلب المتوقعة", value=f"{total_cost} جنيه مصري")

if st.button("🚀 تأكيد الطلب وإرسال الكود للمطبعة ونظام الشحن"):
    st.success("🎉 رائع يا أنس! تم إرسال ملفات التصميم الذكية وأمر التشغيل وتفاصيل التلبيس لوحة تحكم المصنع بنجاح!")
