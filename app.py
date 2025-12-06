import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(layout="centered")

# ——正常按钮（我错了）
st.write("来吧，做个选择👇")
if st.button("🙏 我错了", use_container_width=True):
    st.success("好吧，看你态度不错，原谅你了😎")
    st.balloons()

# ——闪避按钮（独立 HTML 环境，保证 JS 运行）
html_code = """
<div style="position: relative; width: 300px; height: 300px; margin-top: 40px;">
    <button id="runbtn" 
        style="
            position:absolute;
            left:120px;
            top:120px;
            font-size:20px;
            padding:10px 25px;
            transition:0.1s;
            cursor:pointer;
        ">
        我没错
    </button>
</div>

<script>
    const btn = document.getElementById("runbtn");
    const box = btn.parentElement;

    function move() {
        const maxX = box.clientWidth - btn.clientWidth;
        const maxY = box.clientHeight - btn.clientHeight;

        const newX = Math.random() * maxX;
        const newY = Math.random() * maxY;

        btn.style.left = newX + "px";
        btn.style.top = newY + "px";
    }

    btn.addEventListener("mouseover", move);  // PC 鼠标靠近
    btn.addEventListener("click", move);      // PC 点击
    btn.addEventListener("touchstart", move); // 手机触摸
</script>
"""

components.html(html_code, height=400)
