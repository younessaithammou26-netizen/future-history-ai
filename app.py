import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Future & History AI", page_icon="🌍", layout="centered")

st.title("🌍 Future & History AI")
st.caption("المرحلة الأولى: توليد سيناريوهات عربية لقناة الحضارات والحروب والتكنولوجيا")

with st.sidebar:
    st.header("الإعدادات")
    api_key = st.text_input("Groq API Key", type="password", help="أدخل المفتاح هنا فقط. لا تشاركه مع أي شخص.")
    model = st.text_input("Model", value=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"))
    st.info("استعمال الخدمة المجاني خاضع لحدود Groq وقد تتغير النماذج والحصص.")

topic = st.text_input("موضوع الفيديو", placeholder="مثال: كيف غيّر اختراع الطباعة تاريخ العالم؟")
category = st.selectbox("نوع الموضوع", ["الحضارات والتاريخ", "الحروب والتاريخ العسكري", "التكنولوجيا والذكاء الاصطناعي", "تطورات العالم والمستقبل"])
duration = st.selectbox("مدة الفيديو", ["8 دقائق", "10 دقائق", "12 دقيقة"], index=1)
tone = st.selectbox("أسلوب التقديم", ["وثائقي مشوق", "تحليلي وهادئ", "قصة سردية مشوقة"])

st.warning("مهم: هذا الإصدار ينشئ مسودة نصية فقط. راجع الحقائق والمصادر قبل التسجيل أو النشر.")

if st.button("إنشاء سيناريو", type="primary", use_container_width=True):
    if not api_key.strip():
        st.error("أدخل Groq API Key في القائمة الجانبية.")
    elif not topic.strip():
        st.error("اكتب موضوع الفيديو أولاً.")
    else:
        prompt = f"""
أنت كاتب ومحرر أفلام وثائقية عربية. اكتب سيناريو أصلياً باللغة العربية الفصحى لقناة معرفية.
الموضوع: {topic}
التصنيف: {category}
المدة المستهدفة: {duration}
الأسلوب: {tone}

قواعد إلزامية:
- اجعل المقدمة جذابة دون مبالغة أو عناوين مضللة.
- قسّم النص إلى مشاهد/فصول بعناوين واضحة وتقدير زمني لكل جزء.
- اكتب نص التعليق الصوتي كاملاً بلغة عربية فصحى سهلة.
- ميّز بوضوح بين الحقائق المؤكدة والفرضيات أو التوقعات.
- لا تخترع تواريخ أو أرقاماً أو اقتباسات أو أسماء مصادر.
- أضف في النهاية قائمة "حقائق تحتاج إلى تحقق" وقائمة "مصادر موثوقة مقترحة للبحث".
- لا تدّعِ أنك تحققت من مصادر مباشرة أو من أخبار آنية.
- اقترح عنوانين، وصفاً، كلمات مفتاحية، وفكرة للصورة المصغرة.
- لا تستخدم مواد محمية أو تنسخ نصوصاً من أعمال منشورة.
"""
        try:
            client = OpenAI(api_key=api_key.strip(), base_url="https://api.groq.com/openai/v1")
            with st.spinner("يتم إعداد السيناريو..."):
                result = client.chat.completions.create(
                    model=model.strip(),
                    messages=[
                        {"role": "system", "content": "اكتب بالعربية الفصحى. كن دقيقاً، ولا تختلق مصادر أو حقائق."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                )
            script = result.choices[0].message.content or ""
            st.success("تم إنشاء المسودة. راجعها وتحقق من المعلومات قبل استخدامها.")
            st.text_area("السيناريو", value=script, height=520)
            st.download_button("تحميل السيناريو TXT", data=script, file_name="arabic_video_script.txt", mime="text/plain")
        except Exception as e:
            st.error(f"تعذر إنشاء السيناريو: {e}")
            st.caption("تحقق من المفتاح، اسم النموذج، الاتصال، وحدود الاستخدام.")
