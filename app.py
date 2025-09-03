import streamlit as st
import pandas as pd
import io

# 🎨 ألوان الباستيل
PURPLE = "#C8A2C8"   # بنفسجي باستيل
YELLOW = "#FFFACD"   # أصفر باستيل

# 📊 البيانات (مدمجة مباشرة)
data = """sepal_length,sepal_width,petal_length,petal_width,species
5.1	3.5	1.4	0.2	Iris-setosa
4.9	3	1.4	0.2	Iris-setosa
4.7	3.2	1.3	0.2	Iris-setosa
4.6	3.1	1.5	0.2	Iris-setosa
5	3.6	1.4	0.2	Iris-setosa
5.4	3.9	1.7	0.4	Iris-setosa
4.6	3.4	1.4	0.3	Iris-setosa
5	3.4	1.5	0.2	Iris-setosa
4.4	2.9	1.4	0.2	Iris-setosa
4.9	3.1	1.5	0.1	Iris-setosa
5.4	3.7	1.5	0.2	Iris-setosa
4.8	3.4	1.6	0.2	Iris-setosa
4.8	3	1.4	0.1	Iris-setosa
4.3	3	1.1	0.1	Iris-setosa
5.8	4	1.2	0.2	Iris-setosa
5.7	4.4	1.5	0.4	Iris-setosa
5.4	3.9	1.3	0.4	Iris-setosa
5.1	3.5	1.4	0.3	Iris-setosa
5.7	3.8	1.7	0.3	Iris-setosa
5.1	3.8	1.5	0.3	Iris-setosa
5.4	3.4	1.7	0.2	Iris-setosa
5.1	3.7	1.5	0.4	Iris-setosa
4.6	3.6	1	0.2	Iris-setosa
5.1	3.3	1.7	0.5	Iris-setosa
4.8	3.4	1.9	0.2	Iris-setosa
5	3	1.6	0.2	Iris-setosa
5	3.4	1.6	0.4	Iris-setosa
5.2	3.5	1.5	0.2	Iris-setosa
5.2	3.4	1.4	0.2	Iris-setosa
4.7	3.2	1.6	0.2	Iris-setosa
4.8	3.1	1.6	0.2	Iris-setosa
5.4	3.4	1.5	0.4	Iris-setosa
5.2	4.1	1.5	0.1	Iris-setosa
5.5	4.2	1.4	0.2	Iris-setosa
4.9	3.1	1.5	0.1	Iris-setosa
5	3.2	1.2	0.2	Iris-setosa
5.5	3.5	1.3	0.2	Iris-setosa
4.9	3.1	1.5	0.1	Iris-setosa
4.4	3	1.3	0.2	Iris-setosa
5.1	3.4	1.5	0.2	Iris-setosa
5	3.5	1.3	0.3	Iris-setosa
4.5	2.3	1.3	0.3	Iris-setosa
4.4	3.2	1.3	0.2	Iris-setosa
5	3.5	1.6	0.6	Iris-setosa
5.1	3.8	1.9	0.4	Iris-setosa
4.8	3	1.4	0.3	Iris-setosa
5.1	3.8	1.6	0.2	Iris-setosa
4.6	3.2	1.4	0.2	Iris-setosa
5.3	3.7	1.5	0.2	Iris-setosa
5	3.3	1.4	0.2	Iris-setosa
7	3.2	4.7	1.4	Iris-versicolor
6.4	3.2	4.5	1.5	Iris-versicolor
6.9	3.1	4.9	1.5	Iris-versicolor
5.5	2.3	4	1.3	Iris-versicolor
6.5	2.8	4.6	1.5	Iris-versicolor
5.7	2.8	4.5	1.3	Iris-versicolor
6.3	3.3	4.7	1.6	Iris-versicolor
4.9	2.4	3.3	1	Iris-versicolor
6.6	2.9	4.6	1.3	Iris-versicolor
5.2	2.7	3.9	1.4	Iris-versicolor
5	2	3.5	1	Iris-versicolor
5.9	3	4.2	1.5	Iris-versicolor
6	2.2	4	1	Iris-versicolor
6.1	2.9	4.7	1.4	Iris-versicolor
5.6	2.9	3.6	1.3	Iris-versicolor
6.7	3.1	4.4	1.4	Iris-versicolor
5.6	3	4.5	1.5	Iris-versicolor
5.8	2.7	4.1	1	Iris-versicolor
6.2	2.2	4.5	1.5	Iris-versicolor
5.6	2.5	3.9	1.1	Iris-versicolor
5.9	3.2	4.8	1.8	Iris-versicolor
6.1	2.8	4	1.3	Iris-versicolor
6.3	2.5	4.9	1.5	Iris-versicolor
6.1	2.8	4.7	1.2	Iris-versicolor
6.4	2.9	4.3	1.3	Iris-versicolor
6.6	3	4.4	1.4	Iris-versicolor
6.8	2.8	4.8	1.4	Iris-versicolor
6.7	3	5	1.7	Iris-versicolor
6	2.9	4.5	1.5	Iris-versicolor
5.7	2.6	3.5	1	Iris-versicolor
5.5	2.4	3.8	1.1	Iris-versicolor
5.5	2.4	3.7	1	Iris-versicolor
5.8	2.7	3.9	1.2	Iris-versicolor
6	2.7	5.1	1.6	Iris-versicolor
5.4	3	4.5	1.5	Iris-versicolor
6	3.4	4.5	1.6	Iris-versicolor
6.7	3.1	4.7	1.5	Iris-versicolor
6.3	2.3	4.4	1.3	Iris-versicolor
5.6	3	4.1	1.3	Iris-versicolor
5.5	2.5	4	1.3	Iris-versicolor
5.5	2.6	4.4	1.2	Iris-versicolor
6.1	3	4.6	1.4	Iris-versicolor
5.8	2.6	4	1.2	Iris-versicolor
5	2.3	3.3	1	Iris-versicolor
5.6	2.7	4.2	1.3	Iris-versicolor
5.7	3	4.2	1.2	Iris-versicolor
5.7	2.9	4.2	1.3	Iris-versicolor
6.2	2.9	4.3	1.3	Iris-versicolor
5.1	2.5	3	1.1	Iris-versicolor
5.7	2.8	4.1	1.3	Iris-versicolor
6.3	3.3	6	2.5	Iris-virginica
5.8	2.7	5.1	1.9	Iris-virginica
7.1	3	5.9	2.1	Iris-virginica
6.3	2.9	5.6	1.8	Iris-virginica
6.5	3	5.8	2.2	Iris-virginica
7.6	3	6.6	2.1	Iris-virginica
4.9	2.5	4.5	1.7	Iris-virginica
7.3	2.9	6.3	1.8	Iris-virginica
6.7	2.5	5.8	1.8	Iris-virginica
7.2	3.6	6.1	2.5	Iris-virginica
6.5	3.2	5.1	2	Iris-virginica
6.4	2.7	5.3	1.9	Iris-virginica
6.8	3	5.5	2.1	Iris-virginica
5.7	2.5	5	2	Iris-virginica
5.8	2.8	5.1	2.4	Iris-virginica
6.4	3.2	5.3	2.3	Iris-virginica
6.5	3	5.5	1.8	Iris-virginica
7.7	3.8	6.7	2.2	Iris-virginica
7.7	2.6	6.9	2.3	Iris-virginica
6	2.2	5	1.5	Iris-virginica
6.9	3.2	5.7	2.3	Iris-virginica
5.6	2.8	4.9	2	Iris-virginica
7.7	2.8	6.7	2	Iris-virginica
6.3	2.7	4.9	1.8	Iris-virginica
6.7	3.3	5.7	2.1	Iris-virginica
7.2	3.2	6	1.8	Iris-virginica
6.2	2.8	4.8	1.8	Iris-virginica
6.1	3	4.9	1.8	Iris-virginica
6.4	2.8	5.6	2.1	Iris-virginica
7.2	3	5.8	1.6	Iris-virginica
7.4	2.8	6.1	1.9	Iris-virginica
7.9	3.8	6.4	2	Iris-virginica
6.4	2.8	5.6	2.2	Iris-virginica
6.3	2.8	5.1	1.5	Iris-virginica
6.1	2.6	5.6	1.4	Iris-virginica
7.7	3	6.1	2.3	Iris-virginica
6.3	3.4	5.6	2.4	Iris-virginica
6.4	3.1	5.5	1.8	Iris-virginica
6	3	4.8	1.8	Iris-virginica
6.9	3.1	5.4	2.1	Iris-virginica
6.7	3.1	5.6	2.4	Iris-virginica
6.9	3.1	5.1	2.3	Iris-virginica
5.8	2.7	5.1	1.9	Iris-virginica
6.8	3.2	5.9	2.3	Iris-virginica
6.7	3.3	5.7	2.5	Iris-virginica
6.7	3	5.2	2.3	Iris-virginica
6.3	2.5	5	1.9	Iris-virginica
6.5	3	5.2	2	Iris-virginica
6.2	3.4	5.4	2.3	Iris-virginica
5.9	3	5.1	1.8	Iris-virginica
"""

df = pd.read_csv(io.StringIO(data))

# 🖌️ إعداد الواجهة
st.set_page_config(page_title="Iris Dataset Explorer", layout="wide")

st.markdown(
    f"""
    <h1 style='text-align: center; color:{PURPLE};'>
        🌸 Iris Dataset Explorer 🌼
    </h1>
    <p style='text-align: center; color:{YELLOW}; font-size:18px;'>
        واجهة تفاعلية ملونة لفهم بيانات Iris الشهيرة
    </p>
    """,
    unsafe_allow_html=True
)

# 📑 التبويبات
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["📋 البيانات", "🔍 الفلترة", "📊 الإحصائيات", "🎨 الرسوم البيانية", "📚 الوصف"]
)

# 📋 عرض البيانات
with tab1:
    st.subheader("عرض البيانات كاملة")
    st.dataframe(df.style.set_properties(**{
        'background-color': YELLOW,
        'color': 'black',
        'border-color': PURPLE
    }))

# 🔍 فلترة
with tab2:
    st.subheader("فلترة حسب النوع (Species)")
    species = st.selectbox("اختر النوع:", df['species'].unique())
    filtered = df[df['species'] == species]
    st.dataframe(filtered)

# 📊 إحصائيات
with tab3:
    st.subheader("إحصائيات وصفية")
    st.write(df.describe())

# 🎨 الرسوم البيانية
with tab4:
    st.subheader("رسوم بيانية تفاعلية")

    import matplotlib.pyplot as plt

    # Scatter Plot
    st.markdown(f"<h4 style='color:{PURPLE};'>Scatter Plot</h4>", unsafe_allow_html=True)
    x_axis = st.selectbox("اختر المحور X:", df.columns[:-1])
    y_axis = st.selectbox("اختر المحور Y:", df.columns[:-1])

    fig, ax = plt.subplots()
    for sp in df['species'].unique():
        subset = df[df['species'] == sp]
        ax.scatter(subset[x_axis], subset[y_axis], label=sp, alpha=0.7,
                   c=YELLOW if sp == "Iris-setosa" else PURPLE)
    ax.set_xlabel(x_axis)
    ax.set_ylabel(y_axis)
    ax.legend()
    st.pyplot(fig)
    st.info("هذا الرسم يوضح العلاقة بين عمودين تختارهما، مع تلوين النقاط حسب النوع.")

    # Histogram
    st.markdown(f"<h4 style='color:{PURPLE};'>Histogram</h4>", unsafe_allow_html=True)
    column = st.selectbox("اختر العمود للرسم:", df.columns[:-1])

    fig, ax = plt.subplots()
    ax.hist(df[column], bins=15, color=PURPLE, edgecolor="black", alpha=0.7)
    ax.set_xlabel(column)
    ax.set_ylabel("Frequency")
    st.pyplot(fig)
    st.info("الهستوغرام يوضح توزيع القيم داخل العمود المختار.")

    # Boxplot
    st.markdown(f"<h4 style='color:{PURPLE};'>Boxplot</h4>", unsafe_allow_html=True)
    fig, ax = plt.subplots()
    df.boxplot(column=column, by="species", ax=ax, grid=False, color=dict(boxes=PURPLE))
    plt.suptitle("")
    st.pyplot(fig)
    st.info("المخطط الصندوقي يوضح الوسيط، والمدى، والقيم الشاذة لكل نوع.")

    # Correlation Heatmap
    st.markdown(f"<h4 style='color:{PURPLE};'>Correlation Heatmap</h4>", unsafe_allow_html=True)
    corr = df.iloc[:, :-1].corr()

    fig, ax = plt.subplots()
    cax = ax.matshow(corr, cmap="plasma")
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
    plt.yticks(range(len(corr.columns)), corr.columns)
    fig.colorbar(cax)
    st.pyplot(fig)
    st.info("مصفوفة الارتباط توضح قوة العلاقة بين المتغيرات الرقمية.")

# 📚 الوصف
with tab5:
    st.subheader("شرح عن البيانات")
    st.write("""
    🌸 **Iris Dataset** من أشهر مجموعات البيانات في علم البيانات.
    
    - **sepal_length**: طول السبلات.  
    - **sepal_width**: عرض السبلات.  
    - **petal_length**: طول البتلات.  
    - **petal_width**: عرض البتلات.  
    - **species**: نوع الزهرة (Setosa, Versicolor, Virginica).  

    ✨ الهدف من البيانات هو فهم كيف تختلف الأبعاد بين الأنواع الثلاثة.
    """)
