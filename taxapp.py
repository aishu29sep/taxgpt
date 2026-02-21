import streamlit as st

# ---------------------------------------------------------
# PAGE 1 – CHAT ANALYZER 
# ---------------------------------------------------------
def chatbot_page():
    st.header("💬 AI Tax Assistant ( Output)")

    user_input = st.text_input("Ask anything:")

    if st.button("Get Answer"):
        if user_input.strip():
            st.success("Here is a  tax answer:")
            st.write("""
            
            Your question has been processed for new regime 
            In a real AI model, detailed tax logic would be applied.
            Here is a placeholder explanation for demo purposes.
            """)
        else:
            st.warning("Please type something.")

# ---------------------------------------------------------
# PAGE 2 – DOCUMENT ANALYZER (Dummy)
# ---------------------------------------------------------
def document_analyzer_page():
    st.header("📄 Document Analyzer ")

    uploaded_file = st.file_uploader("Upload any document")

    if uploaded_file:
        st.success("Document uploaded successfully!")

        if st.button("Analyze Document"):
            st.info("Document analyzed! Showing  output:")
            st.write("""
            **Extracted Salary Components :**
            - Basic Pay: ₹50,000  
            - HRA: ₹20,000  
            - Special Allowance: ₹10,000  

            **Possible Deductions :**
            - 80C Investment: ₹1,50,000  
            - 80D Medical: ₹25,000  

            **Best Regime :** Old Regime  
            Reason: Higher deductions claimed.
            """)

# ---------------------------------------------------------
# PAGE 3 – OLD vs NEW REGIME (Dummy)
# ---------------------------------------------------------
def regime_page():
    st.header("📊 Old vs New Tax Regime ( Output)")

    income = st.number_input("Enter annual income:", min_value=0)

    if st.button("Compare"):
        st.write(f"**Income Entered:** ₹{income}")
        st.success("Showing  comparison results…")

        st.write("""
        **Old Regime Tax :** ₹45,000  
        **New Regime Tax :** ₹55,000  

        ✔ **Recommendation:** Old Regime ( Reason)
        """)

# ---------------------------------------------------------
# PAGE 4 – ABOUT TAXGPT (NEW)
# ---------------------------------------------------------
def about_page():
    st.header("ℹ️ About TaxGPT")

    st.write("""
    **TaxGPT** is a simplified tax assistance tool designed for:
    - Helping individuals understand tax concepts  
    - Comparing old vs new tax regimes  
    - Uploading documents for tax analysis  
    - Providing easy-to-understand tax breakdowns  

    **This demo version uses  outputs** for hackathons or quick prototypes.  
    A future version can integrate:
    - Real Gemini/OpenAI API  
    - OCR & PDF extraction  
    - Form-16 parsing  
    - Automatic tax computation  
    """)

# ---------------------------------------------------------
# PAGE 5 – TAX INFORMATION CENTER (NEW)
# ---------------------------------------------------------
def info_page():
    st.header("📘 Tax Information Hub (General Knowledge)")

    st.write("### 🧾 Income Tax Slabs (General)")
    st.write("""
    **Old Regime (Approximate  Example):**
    - 0 – ₹2.5 L: No tax  
    - ₹2.5 L – ₹5 L: 5%  
    - ₹5 L – ₹10 L: 20%  
    - Above ₹10 L: 30%  
    """)

    st.write("### 🎯 Common Deductions (General Info)")
    st.write("""
    - **80C:** Investments up to ₹1.5L  
    - **80D:** Medical insurance up to ₹25,000  
    - **80CCD(1B):** Additional NPS ₹50,000  
    - **HRA:** Based on rent + basic salary  
    """)

    st.write("### 💡 Tips to Save Tax")
    st.write("""
    - Invest in ELSS, PPF, LIC, NPS  
    - Buy health insurance  
    - Maintain rent receipts for HRA  
    - Claim savings interest under 80TTA  
    """)

    st.info("These are general  tax tips for demonstration only.")

# ---------------------------------------------------------
# MAIN UI
# ---------------------------------------------------------
def main():
    st.sidebar.title("Navigation")

    pages = {
        "Chat Analyzer": chatbot_page,
        "Document Analyzer": document_analyzer_page,
        "Old vs New Regime": regime_page,
        "About TaxGPT": about_page,
        "Tax Info Center": info_page,
    }

    choice = st.sidebar.radio("Select page", list(pages.keys()))
    pages[choice]()

if __name__ == "__main__":
    main()