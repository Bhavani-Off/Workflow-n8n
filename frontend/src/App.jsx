
import { useState } from "react";
import axios from "axios";
import {
  Bot,
  Ticket,
  Send,
  Loader2,
  CheckCircle,
  AlertCircle,
  Brain,
  ShieldCheck,
  MessageSquare,
  FileSpreadsheet,
  Mail,
} from "lucide-react";

const API_URL = "http://127.0.0.1:8000";

const initialForm = {
  employee_name: "",
  email: "",
  department: "",
  issue: "",
};

const issueCategories = [
  "Login & Authentication",
  "Payment Failure",
  "Refund & Reversal",
  "Wallet & Balance",
  "KYC Verification",
  "QR Code Payment",
  "Mobile Recharge",
  "Transaction History",
  "App Technical Issue",
  "Security & Fraud",
  "Other",
];

function App() {
  const [form, setForm] = useState(initialForm);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const submitTicket = async (e) => {
    e.preventDefault();

    setLoading(true);
    setResult(null);
    setError("");

    try {
      const response = await axios.post(
        `${API_URL}/api/tickets/create`,
        form
      );

      setResult(response.data);

    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Unable to process ticket. Please check the backend."
      );
    } finally {
      setLoading(false);
    }
  };

  const priority = result?.analysis?.priority?.toLowerCase();

  // Use the final decision returned by the backend
  const finalDecision = result?.decision;

  const isHumanReview =
    finalDecision === "HUMAN_REVIEW";

  const finalStatus =
    result?.status ||
    (isHumanReview
      ? "Waiting for human support"
      : "Automatically processed");

  return (
    <div className="min-h-screen bg-slate-50">

      {/* Header */}
      <header className="sticky top-0 z-50 bg-white border-b border-slate-200">
        <div className="max-w-7xl mx-auto px-6 py-5 flex items-center gap-3">

          <div className="bg-indigo-600 p-2 rounded-xl">
            <Bot className="text-white" size={25} />
          </div>

          <div>
            <h1 className="text-xl font-bold text-slate-800">
              Customer Support Dashboard
            </h1>

            <p className="text-sm text-slate-500">
              AI-powered customer support automation
            </p>
          </div>

        </div>
      </header>

      {/* Main */}
      <main className="max-w-7xl mx-auto p-6">

        <div className="mb-8">
          <p className="text-slate-500 mt-1">
            Submit your issue and get AI assistance's response.
          </p>
        </div>

        <div className="grid lg:grid-cols-2 gap-6 items-start">

          {/* Left: Create Ticket Form */}
          <section className="bg-white rounded-2xl border p-6 shadow-sm h-[calc(100vh-220px)] min-h-[400px] overflow-y-auto">

            <div className="flex items-center gap-2 mb-6">
              <Ticket className="text-indigo-600" />

              <h3 className="font-semibold text-lg">
                Create Support Ticket
              </h3>
            </div>

            <form onSubmit={submitTicket} className="space-y-4">

              {/* Customer Name */}
              <div>
                <label className="block text-sm font-medium mb-2">
                  Customer Name
                </label>

                <input
                  name="employee_name"
                  value={form.employee_name}
                  onChange={handleChange}
                  required
                  placeholder="Enter customer name"
                  className="w-full border rounded-lg px-4 py-3 outline-none focus:ring-2 focus:ring-indigo-500"
                />
              </div>

              {/* Email */}
              <div>
                <label className="block text-sm font-medium mb-2">
                  Email Address
                </label>

                <input
                  type="email"
                  name="email"
                  value={form.email}
                  onChange={handleChange}
                  required
                  placeholder="Enter email address"
                  className="w-full border rounded-lg px-4 py-3 outline-none focus:ring-2 focus:ring-indigo-500"
                />
              </div>

              {/* Department */}
              <div>
                <label className="block text-sm font-medium mb-2">
                  Customer Issue Category
                </label>

                <select
                  name="department"
                  value={form.department}
                  onChange={handleChange}
                  required
                  className="w-full border rounded-lg px-4 py-3 outline-none focus:ring-2 focus:ring-indigo-500"
                >
                  <option value="">
                    Select issue category
                  </option>

                  {issueCategories.map((category) => (
                    <option key={category} value={category}>
                      {category}
                    </option>
                  ))}
                </select>
              </div>

              {/* Issue */}
              <div>
                <label className="block text-sm font-medium mb-2">
                  Issue Description
                </label>

                <textarea
                  name="issue"
                  value={form.issue}
                  onChange={handleChange}
                  required
                  minLength={5}
                  rows={5}
                  placeholder="Describe your OkDollar application issue..."
                  className="w-full border rounded-lg px-4 py-3 outline-none resize-none focus:ring-2 focus:ring-indigo-500"
                />
              </div>

              {/* Submit */}
              <button
                type="submit"
                disabled={loading}
                className="w-full flex justify-center items-center gap-2 bg-indigo-600 hover:bg-indigo-700 disabled:opacity-60 text-white font-semibold py-3 rounded-lg"
              >
                {loading ? (
                  <>
                    <Loader2 className="animate-spin" size={18} />
                    AI is processing...
                  </>
                ) : (
                  <>
                    <Send size={18} />
                    Submit Support Ticket
                  </>
                )}
              </button>

            </form>

            {/* Error */}
            {error && (
              <div className="mt-4 p-3 bg-red-50 text-red-700 rounded-lg text-sm">
                {error}
              </div>
            )}

          </section>

          {/* Right: AI Workflow Results */}
          <section className="bg-white rounded-2xl border p-6 shadow-sm h-[calc(100vh-220px)] min-h-[400px] overflow-y-auto">

            <div className="flex items-center gap-2 mb-6">
              <Brain className="text-indigo-600" />

              <h3 className="font-semibold text-lg">
                AI Workflow Results
              </h3>
            </div>

            {/* Empty State */}
            {!result && !loading && (
              <div className="h-80 flex flex-col items-center justify-center text-center text-slate-400">

                <MessageSquare size={45} className="mb-4" />

                <p className="font-medium text-slate-600">
                  No ticket processed yet
                </p>

                <p className="text-sm mt-1">
                  Submit a ticket to view AI results.
                </p>

              </div>
            )}

            {/* Loading */}
            {loading && (
              <div className="h-80 flex flex-col items-center justify-center">

                <Loader2
                  className="animate-spin text-indigo-600 mb-4"
                  size={40}
                />

                <p className="font-semibold text-slate-700">
                  AI agents are working...
                </p>

                <p className="text-sm text-slate-400 mt-2">
                  Analyzing, generating and reviewing your ticket.
                </p>

              </div>
            )}

            {/* Results */}
            {result && (
              <div className="space-y-5">

                {/* Analysis Cards */}
                <div className="grid grid-cols-2 gap-3">

                  <ResultCard
                    label="Category"
                    value={result.analysis?.category}
                  />

                  <ResultCard
                    label="Priority"
                    value={result.analysis?.priority}
                  />

                  <ResultCard
                    label="Sentiment"
                    value={result.analysis?.sentiment}
                  />

                </div>

                {/* Issue Summary */}
                <div className="border rounded-xl p-4">

                  <h4 className="font-semibold flex items-center gap-2 mb-2">
                    <Brain size={17} className="text-indigo-600" />
                    Issue Summary
                  </h4>

                  <p className="text-sm text-slate-600">
                    {result.analysis?.summary || "-"}
                  </p>

                </div>

                {/* AI Response */}
                <div className="border rounded-xl p-4">

                  <h4 className="font-semibold flex items-center gap-2 mb-2">
                    <MessageSquare size={17} className="text-indigo-600" />
                    AI Generated Response
                  </h4>

                  <p className="text-sm text-slate-600 whitespace-pre-line">
                    {result.response || "No response generated."}
                  </p>

                </div>

                {/* Quality Review */}
                {result.review && (
                  <div className="border rounded-xl p-4">

                    <h4 className="font-semibold flex items-center gap-2 mb-2">
                      <ShieldCheck size={17} className="text-indigo-600" />
                      Quality Review
                    </h4>

                    <p className="text-sm text-slate-600">
                      {result.review.feedback || "-"}
                    </p>

                    <p className="text-sm mt-2">
                      Approval:{" "}
                      {result.review.approved
                        ? "Approved"
                        : "Rejected"}
                    </p>
{/* 
                    <p className="text-sm">
                      Quality Score:{" "}
                      {result.review.score ?? 0}/100
                    </p> */}

                    <p className="text-sm">
                      Human review required:{" "}
                      <span
                        className={
                          result.review.needs_human
                            ? "text-amber-600 font-semibold"
                            : "text-green-600 font-semibold"
                        }
                      >
                        {result.review.needs_human ? "Yes" : "No"}
                      </span>
                    </p>

                  </div>
                )}

                {/* Excel and Email Status */}
                <div className="border rounded-xl p-4 space-y-4">

                  <h4 className="font-semibold text-slate-800">
                    Ticket Storage & Notification
                  </h4>

                  {/* Excel Status */}
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-2 text-sm text-slate-700">
                      <FileSpreadsheet size={19} className="text-green-600" />
                      Excel
                    </div>

                    <span className="text-sm font-semibold text-green-600">
                      {result.excel_status || "Status unavailable"}
                    </span>
                  </div>

             {/* Customer Email Status */}
<div className="flex items-center justify-between">
  <div className="flex items-center gap-2 text-sm text-slate-700">
    <Mail size={19} className="text-indigo-600" />
    Customer Email
  </div>

  <span
    className={`text-sm font-semibold ${
      isHumanReview
        ? "text-slate-500"
        : result.customer_email_status === "Sent"
        ? "text-green-600"
        : result.customer_email_status === "Failed"
        ? "text-red-600"
        : "text-slate-500"
    }`}
  >
    {isHumanReview
      ? "Not Required"
      : result.customer_email_status || "Status unavailable"}
  </span>
</div>

{/* Support Email Status */}
<div className="flex items-center justify-between">
  <div className="flex items-center gap-2 text-sm text-slate-700">
    <Mail size={19} className="text-indigo-600" />
    Support Email
  </div>

  <span
    className={`text-sm font-semibold ${
      !isHumanReview
        ? "text-slate-500"
        : result.support_email_status === "Sent"
        ? "text-green-600"
        : result.support_email_status === "Failed"
        ? "text-red-600"
        : "text-slate-500"
    }`}
  >
    {isHumanReview
      ? result.support_email_status || "Status unavailable"
      : "Not Required"}
  </span>
</div>

                </div>

                {/* Final Decision */}
                <div
                  className={`rounded-xl p-4 ${
                    isHumanReview
                      ? "bg-amber-50 border border-amber-200"
                      : "bg-green-50 border border-green-200"
                  }`}
                >

                  <div className="flex items-center gap-2 font-semibold">

                    {isHumanReview ? (
                      <AlertCircle className="text-amber-600" />
                    ) : (
                      <CheckCircle className="text-green-600" />
                    )}

                    {finalDecision || "Decision unavailable"}

                  </div>

                  <p className="text-sm mt-2 text-slate-600">
                    {finalStatus}
                  </p>

                </div>

              </div>
            )}

          </section>

        </div>
      </main>
    </div>
  );
}


function ResultCard({ label, value }) {
  return (
    <div className="bg-slate-50 border rounded-xl p-4">

      <p className="text-xs text-slate-500">
        {label}
      </p>

      <p className="font-semibold text-slate-800 mt-1">
        {value || "-"}
      </p>

    </div>
  );
}


export default App;
