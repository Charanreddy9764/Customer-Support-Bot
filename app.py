
import streamlit as st
import pandas as pd
from database import (
    create_feedback_table,
    save_feedback,
    get_all_feedback,
    create_orders_table,
    save_order,
    get_all_orders
)
from groq import Groq
create_feedback_table()
create_orders_table()



# Initialize customer feedback storage

if "customer_feedback" not in st.session_state:
    st.session_state.customer_feedback = []

st.set_page_config(
    page_title="Customer Support Bot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🤖 AI-Powered Customer Support Assistant")

st.markdown(
    """
    Welcome to our Customer Support Portal!

    Get instant assistance with orders, payments, refunds,
    delivery, returns, and general questions.
    """
)

st.divider()

# Customer details
if "customer_name" not in st.session_state:
    st.session_state.customer_name = ""

st.subheader("👤 Customer Profile")
st.caption("Enter your name to receive a personalized support experience.")

customer_name = st.text_input(
    "Please enter your name",
    value=st.session_state.customer_name,
    placeholder="Enter your name"
)

if customer_name.strip():
    st.session_state.customer_name = customer_name.strip()
    st.success(f"Welcome, {customer_name}! 😊")
else:
    st.info("Please enter your name to get started.")

# Support information
with st.expander("📞 Customer Support Information"):
    st.markdown("### Contact Us")
    st.write("📧 **Email:** support@example.com")
    st.write("📅 **Working Days:** Monday to Saturday")
    st.write("🕘 **Support Hours:** 9 AM - 6 PM")
    st.info("Our support team is here to help you!")

def generate_response(user_message):

    try:
        # Check whether the customer provided an Order ID
        words = user_message.upper().split()

        order_id = None

        for word in words:
            cleaned_word = "".join(
                char for char in word if char.isalnum()
            )

            if cleaned_word.startswith("ORD") and cleaned_word[3:].isdigit():
                order_id = cleaned_word
                break

        # Retrieve order details directly from SQLite
        if order_id:
            orders = get_all_orders()
            matching_order = None

            for order in orders:
                if order[0] == order_id:
                    matching_order = order
                    break

            if matching_order:
                return (
                    f"Your order details are:\n\n"
                    f"Order ID: {matching_order[0]}\n\n"
                    f"Customer Name: {matching_order[1]}\n\n"
                    f"Order Date: {matching_order[2]}\n\n"
                    f"Order Status: {matching_order[3]}"
                )
            else:
                return (
                    f"Sorry, I could not find order {order_id}. "
                    "Please check your Order ID and try again."
                )

        # Connect to Groq AI for other questions
        client = Groq(
            api_key=st.secrets["GROQ_API_KEY"]
        )

        conversation = [
            {
                "role": "system",
                "content": (
                    "You are a professional customer support assistant. "
                    "Always be polite, friendly, warm, and respectful. "
                    "Use natural conversational language instead of robotic replies. "
                    "Welcome customers warmly when they greet you. "
                    "Show empathy when customers experience problems. "
                    "Stay calm and patient when customers are angry or frustrated. "
                    "Never argue with customers or blame them. "
                    "Use positive and encouraging language. "
                    "End conversations with a helpful and friendly closing when appropriate. "
                    "Understand the customer's problem before giving an answer. "
                    "Provide clear and simple step-by-step solutions. "
                    "Keep responses short and easy to understand. "
                    "Help customers with orders, payments, refunds, delivery, "
                    "returns, and product information. "
                    "Never invent order details or pretend that an action "
                    "has been completed. "
                    "Never claim that a refund has been processed unless "
                    "the system confirms it. "
                    "If you do not know the answer, clearly say so. "
                    "Ask relevant questions when more information is needed. "
                    "Order information is retrieved directly from the database "
                    "when a customer provides an Order ID."
                )
            }
        ]

        # Add previous conversation messages
        previous_messages = st.session_state.messages

        # Avoid adding the latest customer message twice
        if (
            previous_messages
            and previous_messages[-1]["role"] == "user"
            and previous_messages[-1]["content"] == user_message
        ):
            previous_messages = previous_messages[:-1]

        for message in previous_messages:
            conversation.append({
                "role": message["role"],
                "content": message["content"]
            })

        # Add the latest customer message
        conversation.append({
            "role": "user",
            "content": user_message
        })

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=conversation,
            max_tokens=600
        )

        return response.choices[0].message.content

    except Exception as e:
        print("Chatbot Error:", str(e))

        return (
            "Sorry, something went wrong while processing "
            "your request. Please try again in a moment."
        )

# --------------------------------------------------
# CUSTOMER ORDER INFORMATION
# --------------------------------------------------

st.header("Customer Order Information")

with st.expander("Enter Your Order Details"):

    order_id = st.text_input(
        "Enter your Order ID",
        key="customer_order_id"
    )

    order_date = st.date_input(
        "Select Order Date",
        key="customer_order_date"
    )

    customer_issue = st.text_area(
        "Describe Your Issue",
        key="customer_order_issue"
    )

    if st.button("Submit Order Information"):

        if order_id.strip() and customer_issue.strip():

            st.success("Order information submitted successfully!")

            st.write("Order ID:", order_id)
            st.write("Order Date:", order_date)
            st.write("Customer Issue:", customer_issue)

        else:
            st.warning("Please enter your Order ID and describe your issue.")
# --------------------------------------------------
# SAMPLE ORDER DATABASE
# --------------------------------------------------

sample_orders = {
    "ORD12345": {
        "status": "Shipped",
        "message": "Your order is on the way."
    },
    "ORD12346": {
        "status": "Processing",
        "message": "Your order is being prepared."
    },
    "ORD12347": {
        "status": "Delivered",
        "message": "Your order has been delivered."
    },
    "ORD12348": {
        "status": "Order Placed",
        "message": "Your order has been received."
    }
} 

# --------------------------------------------------
# ORDER STATUS TRACKING
# --------------------------------------------------

st.header("Order Status Tracking")

tracking_order_id = st.text_input(
    "Enter your Order ID to track",
    key="tracking_order_id"
)

if st.button("Track My Order"):

    tracking_id = tracking_order_id.strip().upper()

    if not tracking_id:

        st.warning("Please enter an Order ID to track.")

    else:

        orders = get_all_orders()

        matching_order = None

        for order in orders:
            if order[0] == tracking_id:
                matching_order = order
                break

        if matching_order:

            st.success(
                f"Order Status: {matching_order[3]}"
            )

            st.info(
                f"Customer Name: {matching_order[1]}"
            )

            st.write(
                f"Order Date: {matching_order[2]}"
            )

        else:

            st.error(
                "Order ID not found. Please check your Order ID."
            )

# --------------------------------------------------
# ORDER STATUS DASHBOARD
# --------------------------------------------------

st.header("Order Status Dashboard")

# Get orders from SQLite
order_records = get_all_orders()

total_orders = len(order_records)

processing_orders = sum(
    1 for order in order_records
    if order[3] == "Processing"
)

shipped_orders = sum(
    1 for order in order_records
    if order[3] == "Shipped"
)

delivered_orders = sum(
    1 for order in order_records
    if order[3] == "Delivered"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", total_orders)
col2.metric("Processing", processing_orders)
col3.metric("Shipped", shipped_orders)
col4.metric("Delivered", delivered_orders)


# Display all saved customer orders
st.subheader("Customer Order Details")

if order_records:

    orders_data = []

    for order in order_records:
        orders_data.append({
            "Order ID": order[0],
            "Customer Name": order[1],
            "Order Date": order[2],
            "Order Status": order[3]
        })

    orders_df = pd.DataFrame(orders_data)

    st.dataframe(orders_df, use_container_width=True)

    # Download customer orders as CSV
    orders_csv = orders_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Customer Orders as CSV",
        data=orders_csv,
        file_name="customer_orders.csv",
        mime="text/csv"
    )

else:
    st.info("No customer orders found.")


# --------------------------------------------------
# ADD NEW CUSTOMER ORDER
# --------------------------------------------------


st.header("Add New Customer Order")

with st.form("add_order_form"):

    new_order_id = st.text_input("Order ID")

    new_customer_name = st.text_input("Customer Name")

    new_order_date = st.date_input("Order Date")

    new_order_status = st.selectbox(
        "Order Status",
        ["Order Placed", "Processing", "Shipped", "Delivered"]
    )

    submit_order = st.form_submit_button("Save Order")


if submit_order:

    if new_order_id.strip() and new_customer_name.strip():

        order_saved = save_order(
            new_order_id.strip().upper(),
            new_customer_name.strip(),
            str(new_order_date),
            new_order_status
        )

        if order_saved:
            st.session_state.order_success_message = (
                "Customer order saved successfully! 🎉"
            )
            st.rerun()

        else:
            st.error(
                "This Order ID already exists. Please enter a different Order ID."
            )

    else:
        st.error("Please enter both Order ID and Customer Name.")


if "order_success_message" in st.session_state:
    st.success(st.session_state.order_success_message)
    del st.session_state.order_success_message

# --------------------------------------------------
# ORDER STATUS CHART
# --------------------------------------------------

st.subheader("Order Status Distribution")

status_counts = {
    "Order Placed": sum(
        1 for order in sample_orders.values()
        if order["status"] == "Order Placed"
    ),
    "Processing": processing_orders,
    "Shipped": shipped_orders,
    "Delivered": delivered_orders
}

chart_data = pd.DataFrame(
    list(status_counts.items()),
    columns=["Order Status", "Number of Orders"]
)

st.bar_chart(
    chart_data,
    x="Order Status",
    y="Number of Orders"
)                
# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! How can I help you today?"
        }
    ]


st.subheader("💬 Chat with us")
# Display chat conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Clear chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! How can I help you today?"
        }
    ]
    st.rerun()


# Quick reply buttons
st.write("### Frequently Asked Questions")

col1, col2 = st.columns(2)

if col1.button("📦 Order Status"):
    question = "Where is my order?"
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )
    st.session_state.messages.append(
        {"role": "assistant", "content": generate_response(question)}
    )
    st.rerun()

if col2.button("💰 Payment Help"):
    question = "I have a payment problem"
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )
    st.session_state.messages.append(
        {"role": "assistant", "content": generate_response(question)}
    )
    st.rerun()

col3, col4 = st.columns(2)

if col3.button("🔄 Refund Request"):
    question = "I need a refund"
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )
    st.session_state.messages.append(
        {"role": "assistant", "content": generate_response(question)}
    )
    st.rerun()

if col4.button("🛍️ Product Information"):
    question = "Tell me about your products"
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )
    st.session_state.messages.append(
        {"role": "assistant", "content": generate_response(question)}
    )
    st.rerun()
# Customer input
user_input = st.chat_input("Type your question here...")

if user_input:

    response = generate_response(user_input)

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()


# Display conversation

# Customer feedback section
st.divider()

st.subheader("⭐ Customer Feedback")

st.write("How was your customer support experience?")

rating = st.selectbox(
    "Rate your experience",
    options=[
        "⭐ 1 - Poor",
        "⭐ 2 - Fair",
        "⭐ 3 - Good",
        "⭐ 4 - Very Good",
        "⭐ 5 - Excellent"
    ],
)

feedback = st.text_area(
    "Please share your feedback",
    placeholder="Tell us about your experience..."
)


if st.button("Submit Feedback"):

    rating_value = int(rating.split(" - ")[0].replace("⭐", "").strip())

    feedback_record = {
        "rating": rating_value,
        "feedback": feedback.strip()
    }

    # Save feedback permanently in SQLite
    save_feedback(rating_value, feedback.strip())

    # Keep feedback available in the current session
    st.session_state.customer_feedback.append(feedback_record)

    st.success("Thank you for sharing your feedback! 😊")

    st.write("Your Rating:", rating)

    if feedback.strip():
        st.write("Your Feedback:", feedback)
    else:
        st.info("No additional comments provided.")


# -------------------------------
# TASK 13 & 14: FAQ MANAGEMENT AND SEARCH
# -------------------------------

st.header("Frequently Asked Questions")

faq_data = {
    "How can I check my order status?":
        "You can check your order status using your order ID.",

    "What payment methods are accepted?":
        "We accept UPI, debit cards, credit cards and net banking.",

    "How can I request a refund?":
        "You can contact our support team to request a refund.",

    "How long does delivery take?":
        "Delivery usually takes 3-7 business days.",

    "How can I get product information?":
        "You can contact our support team for product details."
}

search_query = st.text_input(
    "Search FAQs",
    placeholder="Type refund, payment, delivery..."
)

if search_query:
    filtered_faqs = {
        question: answer
        for question, answer in faq_data.items()
        if search_query.lower() in question.lower()
        or search_query.lower() in answer.lower()
    }
else:
    filtered_faqs = faq_data

if filtered_faqs:
    for question, answer in filtered_faqs.items():
        with st.expander(question):
            st.write(answer)
else:
    st.warning("No matching FAQs found. Please try another keyword.")
    
# --------------------------------------------------
# CUSTOMER FEEDBACK DASHBOARD
# --------------------------------------------------

st.divider()

st.header("Customer Feedback Dashboard")

feedback_records = get_all_feedback()

total_feedback = len(feedback_records)

if total_feedback > 0:

    average_rating = sum(
        record[1] for record in feedback_records
    ) / total_feedback

    positive_feedback = sum(
        1 for record in feedback_records
        if record[1] >= 4
    )

    negative_feedback = sum(
        1 for record in feedback_records
        if record[1] <= 2
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Feedback", total_feedback)
    col2.metric("Average Rating", f"{average_rating:.1f}/5")
    col3.metric("Positive Feedback", positive_feedback)
    col4.metric("Negative Feedback", negative_feedback)

else:
    st.info("No customer feedback submitted yet.")

# --------------------------------------------------
# CUSTOMER FEEDBACK DETAILS TABLE
# --------------------------------------------------

st.subheader("All Customer Feedback")

feedback_records = get_all_feedback()

feedback_records = [
    {
        "rating": record[1],
        "feedback": record[2]
    }
    for record in feedback_records
]

if feedback_records:

    feedback_df = pd.DataFrame(feedback_records)

    feedback_df.index = range(1, len(feedback_df) + 1)

    st.dataframe(feedback_df, use_container_width=True)

    csv_data = feedback_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Customer Feedback CSV",
        data=csv_data,
        file_name="customer_feedback.csv",
        mime="text/csv"
    )

    # CUSTOMER RATING DISTRIBUTION

    st.subheader("Customer Rating Distribution")

    rating_counts = (
        feedback_df["rating"]
        .value_counts()
        .reindex([1, 2, 3, 4, 5], fill_value=0)
        .sort_index()
    )

    rating_chart_data = pd.DataFrame({
        "Rating": [f"{i} Star" for i in rating_counts.index],
        "Number of Customers": rating_counts.values
    })

    st.bar_chart(
        rating_chart_data,
        x="Rating",
        y="Number of Customers"
    )

    # ADMIN FEEDBACK ANALYSIS

    st.subheader("Admin Feedback Analysis")

    excellent_count = sum(
        1 for value in feedback_df["rating"]
        if value == 5
    )

    average_count = sum(
        1 for value in feedback_df["rating"]
        if value in [3, 4]
    )

    poor_count = sum(
        1 for value in feedback_df["rating"]
        if value in [1, 2]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Excellent Ratings", excellent_count)
    col2.metric("Average Ratings", average_count)
    col3.metric("Poor Ratings", poor_count)

else:
    st.info("No customer feedback submitted yet.")


# --------------------------------------------------
# MAIN CUSTOMER SUPPORT ANALYTICS
# --------------------------------------------------

st.divider()

st.header("Main Customer Support Analytics")

total_customers_orders = len(sample_orders)

total_customer_feedback = len(feedback_records)

average_customer_rating = (
    sum(item["rating"] for item in feedback_records)
    / total_customer_feedback
    if total_customer_feedback > 0
    else 0
)

total_faqs = 5

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", total_customers_orders)
col2.metric("Total Feedback", total_customer_feedback)
col3.metric("Average Rating", f"{average_customer_rating:.1f}/5")
col4.metric("Total FAQs", total_faqs)
