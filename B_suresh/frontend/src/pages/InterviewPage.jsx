import React, { useState, useEffect } from 'react';
import api from '../services/api';
import { CheckSquare, Sparkles, Send, Award, BookOpen, AlertCircle, ArrowLeft } from 'lucide-react';

export const InterviewPage = ({ setActiveTab }) => {
  const [questions, setQuestions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [category, setCategory] = useState('All');
  const [activeQuestion, setActiveQuestion] = useState(null);
  const [userAnswer, setUserAnswer] = useState('');
  const [feedback, setFeedback] = useState(null);
  const [evaluating, setEvaluating] = useState(false);

  useEffect(() => {
    fetchQuestions();
  }, [category]);

  const fetchQuestions = async () => {
    try {
      const res = await api.get(`/interview/questions?category=${category}`);
      setQuestions(res.data);
      if (res.data.length > 0) {
        setActiveQuestion(res.data[0]);
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleEvaluate = async (e) => {
    e.preventDefault();
    if (!userAnswer.trim() || !activeQuestion) return;

    setEvaluating(true);
    try {
      const res = await api.post('/interview/evaluate', {
        question_id: activeQuestion.id,
        user_answer: userAnswer
      });
      setFeedback(res.data);
    } catch (err) {
      alert('Error evaluating response. Please try again.');
    } finally {
      setEvaluating(false);
    }
  };

  if (loading) return <div className="text-center py-12 text-slate-400">Loading interview prep simulator...</div>;

  return (
    <div className="space-y-8 pb-12 max-w-5xl mx-auto">

      {/* Back Button */}
      <button
        onClick={() => setActiveTab('dashboard')}
        className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold text-slate-300 hover:text-white bg-slate-900 hover:bg-slate-800 border border-slate-800 hover:border-slate-700 transition-all group"
      >
        <ArrowLeft className="w-3.5 h-3.5 group-hover:-translate-x-0.5 transition-transform" />
        Back to Dashboard
      </button>
      
      {/* Header */}
      <div className="glass-panel p-6 space-y-4">
        <div>
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-950/80 border border-blue-800/60 text-blue-300 text-xs font-semibold uppercase mb-2">
            <Sparkles className="w-3.5 h-3.5 text-blue-400" /> AI Interview Coach
          </div>
          <h1 className="text-3xl font-black text-white">AI Mock Interview Simulator</h1>
          <p className="text-xs text-slate-400 mt-1">Practice role-specific interview questions and receive instant AI feedback evaluation.</p>
        </div>

        {/* Category Tabs */}
        <div className="flex gap-2">
          {['All', 'Technical', 'Role-specific', 'HR'].map(cat => (
            <button
              key={cat}
              onClick={() => setCategory(cat)}
              className={`px-3 py-1.5 rounded-xl text-xs font-semibold transition-all ${
                category === cat
                  ? 'bg-blue-600 text-white shadow-md shadow-blue-600/20'
                  : 'bg-slate-950 text-slate-400 border border-slate-800 hover:text-white'
              }`}
            >
              {cat}
            </button>
          ))}
        </div>
      </div>

      {/* Main Grid: Questions List & Active Simulator */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        
        {/* Questions Selector List */}
        <div className="glass-panel p-4 space-y-2 max-h-[500px] overflow-y-auto">
          <div className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">Select Question</div>
          {questions.map(q => (
            <div
              key={q.id}
              onClick={() => {
                setActiveQuestion(q);
                setUserAnswer('');
                setFeedback(null);
              }}
              className={`p-3 rounded-xl border text-xs cursor-pointer transition-all ${
                activeQuestion?.id === q.id
                  ? 'bg-blue-950/60 border-blue-600 text-white font-semibold'
                  : 'bg-slate-950 border-slate-800/80 text-slate-400 hover:text-slate-200'
              }`}
            >
              <div className="flex items-center justify-between text-[10px] text-blue-400 uppercase font-bold mb-1">
                <span>{q.category}</span>
                <span>Role: {q.target_role}</span>
              </div>
              <p className="line-clamp-2">{q.question}</p>
            </div>
          ))}
        </div>

        {/* Practice & Feedback Panel */}
        <div className="md:col-span-2 space-y-6">
          {activeQuestion ? (
            <div className="glass-panel p-6 space-y-6">
              
              <div>
                <span className="px-2.5 py-0.5 rounded text-[10px] font-bold uppercase tracking-wider bg-blue-950 text-blue-400 border border-blue-800">
                  Category: {activeQuestion.category}
                </span>
                <h3 className="text-xl font-bold text-white mt-2">{activeQuestion.question}</h3>
              </div>

              {/* User Answer Textarea */}
              <form onSubmit={handleEvaluate} className="space-y-4">
                <div>
                  <label className="block text-xs font-bold text-slate-300 mb-2">Your Answer:</label>
                  <textarea
                    rows={5}
                    value={userAnswer}
                    onChange={(e) => setUserAnswer(e.target.value)}
                    placeholder="Type your response using the STAR method (Situation, Task, Action, Result)..."
                    className="w-full bg-slate-950 text-xs text-white p-4 rounded-xl border border-slate-800 focus:outline-none focus:border-blue-500"
                  />
                </div>

                <button
                  type="submit"
                  disabled={!userAnswer.trim() || evaluating}
                  className="px-6 py-2.5 rounded-xl text-xs font-bold bg-gradient-to-r from-blue-600 to-indigo-600 text-white disabled:opacity-50 shadow-md shadow-blue-600/20"
                >
                  {evaluating ? 'Evaluating Answer...' : 'Submit & Get AI Feedback'}
                </button>
              </form>

              {/* Feedback Section */}
              {feedback && (
                <div className="p-5 rounded-2xl bg-slate-950 border border-slate-800 space-y-4 animate-fadeIn">
                  <div className="flex items-center justify-between">
                    <h4 className="font-bold text-white text-sm">AI Response Evaluation</h4>
                    <span className="px-3 py-1 rounded-lg bg-blue-950 text-blue-300 border border-blue-800 font-extrabold text-sm">
                      Score: {feedback.score}%
                    </span>
                  </div>

                  <p className="text-xs text-slate-300 leading-relaxed bg-slate-900 p-3 rounded-xl border border-slate-800">
                    <span className="font-bold text-blue-400">Feedback:</span> {feedback.feedback}
                  </p>

                  <div className="space-y-1.5">
                    <div className="text-xs font-bold text-slate-300">Key Improvement Suggestions:</div>
                    <ul className="space-y-1 text-xs text-slate-400">
                      {feedback.key_improvements.map((imp, idx) => (
                        <li key={idx} className="flex items-center gap-1.5">
                          <span className="text-amber-400 font-bold">•</span>
                          <span>{imp}</span>
                        </li>
                      ))}
                    </ul>
                  </div>

                  <div className="p-3 rounded-xl bg-emerald-950/20 border border-emerald-900/40 space-y-1">
                    <div className="text-[11px] font-bold text-emerald-400 uppercase">Sample Enhanced Answer</div>
                    <p className="text-xs text-emerald-200">{feedback.sample_enhanced_answer}</p>
                  </div>
                </div>
              )}

            </div>
          ) : null}
        </div>

      </div>

    </div>
  );
};
