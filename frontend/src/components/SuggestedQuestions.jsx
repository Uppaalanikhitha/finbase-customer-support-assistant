const suggestions = [
  {
    icon: "💰",
    title: "Fixed Deposits",
    description: "Interest rates and maturity",
    question: "What is the minimum fixed deposit amount?",
  },
  {
    icon: "💳",
    title: "Credit Cards",
    description: "Fees and rewards",
    question: "What are the cashback benefits of the Neo credit card?",
  },
  {
    icon: "🏦",
    title: "Personal Loans",
    description: "EMI and foreclosure",
    question: "What are the personal loan foreclosure charges?",
  },
  {
    icon: "🔒",
    title: "KYC & Security",
    description: "Verification and fraud",
    question: "What documents are accepted for KYC?",
  },
  {
    icon: "📱",
    title: "Payments & UPI",
    description: "Transactions and refunds",
    question: "How long does a failed UPI payment take to reverse?",
  },
  {
    icon: "💵",
    title: "Savings Accounts",
    description: "Balance and banking services",
    question: "What is the minimum balance for a savings account?",
  },
];

export default function SuggestedQuestions({ onSelect, loading }) {
  return (
    <section className="suggestions">
      <h2>How can we help you?</h2>

      <p>
        Ask questions about FinBase financial products and services.
      </p>

      <div className="suggestion-grid">
        {suggestions.map((item) => (
          <button
            key={item.title}
            className="suggestion-card"
            onClick={() => onSelect(item.question)}
            disabled={loading}
          >
            <span className="suggestion-icon">{item.icon}</span>
            <strong>{item.title}</strong>
            <span>{item.description}</span>
          </button>
        ))}
      </div>
    </section>
  );
}