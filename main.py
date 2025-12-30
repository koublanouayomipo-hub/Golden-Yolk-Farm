import streamlit as st
import datetime
from PIL import Image
import os

# Page configuration
st.set_page_config(
    page_title="Golden Yolk Farms Calculator",
    page_icon="logo.png",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS with GOLD BACKGROUND
st.markdown("""
<style>
    /* Main app background - GOLD THEME */
    .stApp {
        background: linear-gradient(135deg, #FFF9C4 0%, #FFECB3 50%, #FFE082 100%);
        background-attachment: fixed;
    }
    
    /* Main content area styling */
    .main .block-container {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 20px;
        padding: 2rem;
        margin-top: 1rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 32px rgba(183, 135, 11, 0.2);
        border: 2px solid #FFD166;
    }
    
    /* Color theme */
    :root {
        --gold: #FFD166;
        --dark-gold: #D4A017;
        --brown: #8B4513;
        --green: #228B22;
        --light-bg: #FFF9F0;
    }
    
    .header-container {
        background: linear-gradient(135deg, #FFD166 0%, #FFB347 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 12px rgba(139, 69, 19, 0.1);
        border: 3px solid #B8860B;
    }
    
    .business-name {
        color: #8B4513;
        font-weight: 800;
        font-size: 2.8rem;
        margin: 0;
        text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.1);
    }
    
    .business-tagline {
        color: #8B4513;
        font-size: 1.2rem;
        opacity: 0.9;
        margin: 0.5rem 0;
    }
    
    .total-display {
        background: linear-gradient(135deg, #06D6A0 0%, #06A67E 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        border: 2px solid #059669;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #FFD166 0%, #FFB347 100%);
        color: #8B4513;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s;
        width: 100%;
        border: 2px solid #B8860B;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(255, 209, 102, 0.3);
        background: linear-gradient(135deg, #FFC107 0%, #FF9800 100%);
    }
    
    /* Form styling */
    .stForm {
        background: rgba(255, 255, 255, 0.95);
        padding: 1.5rem;
        border-radius: 15px;
        border: 2px solid #FFD166;
        margin-bottom: 1rem;
    }
    
    /* Table styling */
    .dataframe {
        width: 100%;
    }
    
    .dataframe th {
        background-color: #FFD166;
        color: #8B4513;
        font-weight: bold;
        padding: 10px;
        text-align: left;
        border: 1px solid #B8860B;
    }
    
    .dataframe td {
        padding: 8px;
        border-bottom: 1px solid #FFD166;
        background: rgba(255, 248, 225, 0.7);
    }
    
    /* Input fields styling */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input {
        background: rgba(255, 255, 255, 0.9);
        border: 2px solid #FFD166;
        border-radius: 8px;
    }
    
    /* Info/warning/success boxes */
    .stAlert {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 10px;
        border-left: 5px solid #FFD166;
    }
    
    /* Footer styling */
    .footer-container {
        background: linear-gradient(135deg, #FFD166 0%, #FFB347 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin-top: 2rem;
        border: 3px solid #B8860B;
        text-align: center;
    }
    
    /* Remove Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'items' not in st.session_state:
    st.session_state['items'] = []
if 'grand_total' not in st.session_state:
    st.session_state['grand_total'] = 0
if 'invoice_number' not in st.session_state:
    st.session_state['invoice_number'] = 1001

# =========================================
# HEADER WITH YOUR LOGO
# =========================================

# Try to load and display your logo
LOGO_PATH = r"C:\Users\user\Desktop\STREAMLIT EGG APP\logo.png"

st.markdown("<div class='header-container'>", unsafe_allow_html=True)

# Create columns for layout
col1, col2 = st.columns([1, 2])

with col1:
    try:
        if os.path.exists(LOGO_PATH):
            logo = Image.open(LOGO_PATH)
            st.image(logo, width=120)
        else:
            # Try alternative names if logo.png doesn't exist
            possible_names = ["logo.png", "Logo.png", "LOGO.PNG", "logo.jpg", "logo.jpeg"]
            logo_found = False
            
            for logo_name in possible_names:
                alt_path = os.path.join(r"C:\Users\user\Desktop\STREAMLIT EGG APP", logo_name)
                if os.path.exists(alt_path):
                    logo = Image.open(alt_path)
                    st.image(logo, width=120)
                    logo_found = True
                    break
            
            if not logo_found:
                # Show a placeholder if no logo found
                st.markdown("""
                <div style="width: 120px; height: 120px; background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%); 
                            border-radius: 50%; display: flex; align-items: center; 
                            justify-content: center; border: 3px solid #B8860B;">
                    <span style="color: #8B4513; font-weight: bold; font-size: 14px;">🥚</span>
                </div>
                """, unsafe_allow_html=True)
                
    except Exception as e:
        st.error(f"Error loading logo: {str(e)}")
        # Fallback placeholder
        st.markdown("""
        <div style="width: 120px; height: 120px; background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%); 
                    border-radius: 50%; display: flex; align-items: center; 
                    justify-content: center; border: 3px solid #B8860B;">
            <span style="color: #8B4513; font-weight: bold; font-size: 14px;">🥚</span>
        </div>
        """, unsafe_allow_html=True)

with col2:
    st.markdown("<h1 class='business-name'>GOLDEN YOLK FARMS</h1>", unsafe_allow_html=True)
    st.markdown("<p class='business-tagline'>Premium Quality Fresh Eggs</p>", unsafe_allow_html=True)
    st.markdown("<small style='color: #8B4513; opacity: 0.8;'>📍 Fresh Daily Delivery Available</small>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# Business contact info
contact_col1, contact_col2, contact_col3 = st.columns(3)
with contact_col1:
    st.markdown("**📞 Phone:** +234 803 348 9052")
with contact_col2:
    st.markdown("**📧 Email:** oladunniokuneye@yahoo.com")
with contact_col3:
    st.markdown("**🕒 Hours:** Open 24 Hours")

st.markdown("---")

# Main form for custom items
st.markdown("<div class='stForm'>", unsafe_allow_html=True)
with st.form(key='item_form', clear_on_submit=True):
    st.markdown("### Add Item to Order")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        item = st.text_input("Item Description", placeholder="e.g., Eggs Tray")
    with col2:
        quantity = st.number_input("Quantity", min_value=1.0, step=1.0, value=1.0, format="%.2f")
    with col3:
        price = st.number_input("Price (₦)", min_value=0.0, value=1800.0, step=100.0, format="%.2f")
    
    submit_button = st.form_submit_button(label='ADD TO ORDER', use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# Handle form submission
if submit_button:
    if item.strip() == "":
        st.warning("Please enter an item name.")
    elif price <= 0:
        st.warning("Please enter a valid price.")
    else:
        total = price * quantity
        st.session_state['items'].append({
            "name": item, 
            "quantity": quantity,
            "price": price,
            "total": total
        })
        st.session_state['grand_total'] += total
        st.success(f"✅ Added: **{item}** × **{quantity}** = **₦{total:,.2f}**")
        st.rerun()

st.markdown("---")

# Display items table
if st.session_state['items']:
    st.markdown("### 📋 Current Order")
    
    # Table header
    col1, col2, col3, col4, col5 = st.columns([4, 1.5, 2, 2, 1])
    
    with col1:
        st.markdown("**Item Description**")
    with col2:
        st.markdown("**Qty**")
    with col3:
        st.markdown("**Price (₦)**")
    with col4:
        st.markdown("**Total (₦)**")
    with col5:
        st.markdown("**Remove**")
    
    st.markdown("---")
    
    # Items rows
    for i, itm in enumerate(st.session_state['items']):
        col1, col2, col3, col4, col5 = st.columns([4, 1.5, 2, 2, 1])
        
        with col1:
            st.write(f"{itm['name']}")
        with col2:
            qty_display = f"{itm['quantity']:.0f}" if itm['quantity'].is_integer() else f"{itm['quantity']:.2f}"
            st.write(qty_display)
        with col3:
            st.write(f"₦{itm['price']:,.2f}")
        with col4:
            st.write(f"₦{itm['total']:,.2f}")
        with col5:
            if st.button("🗑️", key=f"delete_{i}"):
                st.session_state['grand_total'] -= itm['total']
                st.session_state['items'].pop(i)
                st.rerun()
    
    st.markdown("---")
    
    # Summary section
    items_count = len(st.session_state['items'])
    
    # GRAND TOTAL
    st.markdown("<div class='total-display'>", unsafe_allow_html=True)
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("<h2 style='color: white; margin: 0;'>ORDER TOTAL</h2>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<h1 style='color: white; text-align: right; margin: 0;'>₦{st.session_state['grand_total']:,.2f}</h1>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Action Buttons
    st.markdown("### 📄 Invoice Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🖨️ PRINT INVOICE", use_container_width=True):
            st.session_state['invoice_number'] += 1
            st.success(f"**Invoice #{st.session_state['invoice_number']}** ready for printing! 🎉")
    
    with col2:
        if st.button("📧 EMAIL INVOICE", use_container_width=True):
            st.info("✉️ Invoice email functionality would be implemented here")
    
    with col3:
        if st.button("🔄 NEW ORDER", use_container_width=True):
            st.session_state['items'] = []
            st.session_state['grand_total'] = 0
            st.session_state['invoice_number'] += 1
            st.rerun()
    
    # Download button - FIXED: Changed to GOLDEN YOLK FARMS
    invoice_content = f"""GOLDEN YOLK FARMS - INVOICE #{st.session_state['invoice_number']}
{'='*50}
Date: {datetime.datetime.now().strftime('%d.%m.%Y')}
Time: {datetime.datetime.now().strftime('%I:%M %p')}

{'='*50}
ORDER DETAILS:
{'='*50}
Item\t\tQty\tPrice\tTotal
{'-'*50}
"""
    
    for item in st.session_state['items']:
        invoice_content += f"{item['name']}\t{item['quantity']:.0f}\t₦{item['price']:,.2f}\t₦{item['total']:,.2f}\n"
    
    invoice_content += f"{'='*50}\n"
    invoice_content += f"Total Items: {len(st.session_state['items'])}\n"
    invoice_content += f"GRAND TOTAL: ₦{st.session_state['grand_total']:,.2f}\n"
    invoice_content += f"{'='*50}\n"
    invoice_content += "Thank you for choosing Golden Yolk Farms!\n"
    invoice_content += "📍 Premium Quality Fresh Eggs\n"
    invoice_content += "📞 +234 803 348 9052 | oladunniokuneye@yahoo.com\n"
    
    st.download_button(
        label="📥 DOWNLOAD INVOICE",
        data=invoice_content,
        file_name=f"golden_yolk_invoice_{st.session_state['invoice_number']}.txt",
        mime="text/plain",
        use_container_width=True
    )
    
    # Clear all button
    if st.button("⚠️ CLEAR ALL ITEMS", use_container_width=True):
        st.session_state['items'] = []
        st.session_state['grand_total'] = 0
        st.rerun()
    
else:
    # Empty state
    st.info("📝 **No items added yet.** Use the form above to add items.")
    
    st.markdown("---")
    st.markdown("""
    ### 🚀 How to use:
    1. **Enter item description**
    2. Enter **quantity**
    3. Enter **price per item**
    4. Click **'ADD TO ORDER'** button
    5. Review your **order summary**
    6. **Print, email, or download** your invoice
    """)

# Footer with business info - FIXED: Changed to GOLDEN YOLK FARMS
st.markdown("<div class='footer-container'>", unsafe_allow_html=True)
st.markdown("<h4 style='color: #8B4513; margin: 0.5rem 0;'>Golden Yolk Farms</h4>", unsafe_allow_html=True)
st.markdown("<p style='color: #8B4513; opacity: 0.8; margin: 0.5rem 0; font-size: 0.9rem;'>Farm Fresh • Daily Delivery • Premium Quality</p>", unsafe_allow_html=True)
st.markdown("<p style='color: #8B4513; opacity: 0.6; font-size: 0.8rem; margin: 0;'>© 2024 Golden Yolk Farms. All rights reserved.</p>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# Debug info (hidden by default, can be enabled if needed)
if st.checkbox("Show debug info", value=False):
    st.write("### Debug Information")
    st.write(f"Logo path being checked: `{LOGO_PATH}`")
    st.write(f"Logo exists: `{os.path.exists(LOGO_PATH)}`")
    st.write(f"Session items: {len(st.session_state['items'])}")
    st.write(f"Grand total: ₦{st.session_state['grand_total']:,.2f}")