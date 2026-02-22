import React, { useState } from 'react';
import { ShieldCheck, ArrowRight, HeartPulse } from 'lucide-react';

const TrustBadge = () => (
    <div className="trust-badge">
        <ShieldCheck size={16} />
        <span>Hospital Verified • Direct Payout</span>
    </div>
);

const CampaignCard = ({ campaign, onDonate }) => {
    const percent = Math.min((campaign.current_amount / campaign.goal_amount) * 100, 100);

    return (
        <div className="glass-panel">
            <TrustBadge />
            <h3>{campaign.title}</h3>
            <p className="text-muted mt-4" style={{ minHeight: '60px' }}>{campaign.description}</p>

            <div className="mt-4">
                <div className="flex-between mb-2">
                    <span style={{ fontWeight: '600' }}>₹{campaign.current_amount.toLocaleString()}</span>
                    <span className="text-muted">of ₹{campaign.goal_amount.toLocaleString()} goals</span>
                </div>
                <div className="progress-container">
                    <div className="progress-fill" style={{ width: `${percent}%` }}></div>
                </div>
            </div>

            <div className="flex-between mt-4 border-t" style={{ borderTop: '1px solid rgba(255,255,255,0.1)', paddingTop: '1rem' }}>
                <div>
                    <p className="text-muted" style={{ fontSize: '0.875rem' }}>Treating Hospital</p>
                    <p style={{ fontWeight: '500' }}>{campaign.hospital_name}</p>
                </div>
                <button className="btn-primary" onClick={() => onDonate(campaign)}>
                    Donate
                </button>
            </div>
        </div>
    );
};

const CheckoutModal = ({ campaign, onClose, onSuccess }) => {
    const [amount, setAmount] = useState('');
    const [status, setStatus] = useState('idle'); // idle, processing, success

    const handleDonate = () => {
        const numAmount = parseFloat(amount);
        if (!numAmount || isNaN(numAmount) || numAmount <= 0) return;
        setStatus('processing');

        // Simulate API call to FastAPI backend
        setTimeout(() => {
            setStatus('success');
            onSuccess(numAmount); // Immediately update the UI in the background
            setTimeout(onClose, 2000); // Close after 2s of success message
        }, 1500);
    };

    return (
        <div className="modal-overlay">
            <div className="modal-content">
                {status === 'success' ? (
                    <div style={{ textAlign: 'center', padding: '2rem 0' }}>
                        <div style={{
                            width: '60px', height: '60px',
                            background: 'var(--secondary-color)',
                            borderRadius: '50%',
                            display: 'flex', alignItems: 'center', justifyContent: 'center',
                            margin: '0 auto 1rem auto'
                        }}>
                            <ShieldCheck size={32} color="white" />
                        </div>
                        <h3>Thank You!</h3>
                        <p className="text-muted">Your payment is being routed securely to {campaign.hospital_name}'s bank account.</p>
                    </div>
                ) : (
                    <>
                        <div className="flex-between mb-2">
                            <h3>Donate Securely</h3>
                            <button onClick={onClose} style={{ background: 'none', border: 'none', color: 'white', cursor: 'pointer', fontSize: '1.5rem' }}>&times;</button>
                        </div>

                        <div style={{ padding: '1rem', background: 'rgba(79, 70, 229, 0.1)', borderRadius: '8px', border: '1px solid rgba(79, 70, 229, 0.3)', marginBottom: '1.5rem' }}>
                            <p style={{ fontSize: '0.9rem', color: '#a5b4fc' }}>
                                <span style={{ fontWeight: 'bold' }}>Transparency Guarantee: </span>
                                Funds will bypass personal accounts and be directly credited to <strong>{campaign.hospital_name}</strong>.
                            </p>
                        </div>

                        <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Amount (₹)</label>
                        <input
                            type="number"
                            className="input-field"
                            placeholder="Enter amount"
                            value={amount}
                            onChange={(e) => setAmount(e.target.value)}
                            disabled={status === 'processing'}
                        />

                        <button
                            className="btn-primary"
                            style={{ width: '100%', marginTop: '0.5rem', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '0.5rem' }}
                            onClick={handleDonate}
                            disabled={status === 'processing'}
                        >
                            {status === 'processing' ? 'Processing via Stripe...' : 'Complete Donation Securely'}
                        </button>
                    </>
                )}
            </div>
        </div>
    );
};

const initialCampaigns = [
    {
        id: 1,
        title: "Urgent Heart Surgery for 5yo Aryan",
        description: "Aryan congenital heart defect requires immediate surgery. Verified documents uploaded.",
        goal_amount: 500000,
        current_amount: 320000,
        hospital_name: "Apollo Hospitals Elite"
    },
    {
        id: 2,
        title: "Cancer Treatment Support for Mrs. Sharma",
        description: "6 cycles of chemotherapy remaining. All funds route directly to the oncology ward.",
        goal_amount: 800000,
        current_amount: 156000,
        hospital_name: "Tata Memorial Centre"
    },
    {
        id: 3,
        title: "Accident Victim Needs Orthopedic Surgery",
        description: "Road accident victim requiring plates. Hospital bank details verified by our team.",
        goal_amount: 250000,
        current_amount: 210000,
        hospital_name: "City Care Super Specialty"
    }
];

function App() {
    const [selectedCampaign, setSelectedCampaign] = useState(null);
    const [campaigns, setCampaigns] = useState(initialCampaigns);

    const handleDonationSuccess = (amount, campaignId) => {
        setCampaigns(prev => prev.map(c =>
            c.id === campaignId
                ? { ...c, current_amount: c.current_amount + amount }
                : c
        ));
    };

    return (
        <>
            <div className="container">
                {/* Navigation */}
                <nav style={{ padding: '1.5rem 0', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontWeight: 'bold', fontSize: '1.25rem' }}>
                        <HeartPulse color="var(--primary-color)" />
                        DirectCare
                    </div>
                    <div>
                        <button style={{ background: 'none', border: 'none', color: 'white', marginRight: '1.5rem', cursor: 'pointer' }} onClick={() => alert("Hospital Registration Flow coming soon!")}>For Hospitals</button>
                        <button className="btn-primary" style={{ padding: '0.5rem 1rem' }} onClick={() => alert("Admin Dashboard Login coming soon!")}>Admin Login</button>
                    </div>
                </nav>

                {/* Hero Section */}
                <section className="hero">
                    <TrustBadge />
                    <h1>Help Patients.<br />Fund Hospitals Directly.</h1>
                    <p className="subtitle">
                        Say goodbye to donation fraud. Our platform ensures 100% of your money goes straight to the verified hospital bank account, completely bypassing personal accounts.
                    </p>
                    <div style={{ display: 'flex', gap: '1rem', justifyContent: 'center', marginTop: '2rem' }}>
                        <button className="btn-primary" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }} onClick={() => {
                            document.getElementById('campaigns').scrollIntoView({ behavior: 'smooth' });
                        }}>
                            Browse Verified Cases <ArrowRight size={18} />
                        </button>
                        <button style={{
                            background: 'rgba(255,255,255,0.1)',
                            border: '1px solid rgba(255,255,255,0.2)',
                            color: 'white',
                            padding: '0.75rem 1.5rem',
                            borderRadius: '8px',
                            cursor: 'pointer'
                        }} onClick={() => alert("Patient Document Upload Flow coming soon!")}>
                            Register as Patient
                        </button>
                    </div>
                </section>

                {/* Campaign Feed Section */}
                <section id="campaigns" style={{ padding: '4rem 0' }}>
                    <h2 style={{ textAlign: 'center', marginBottom: '1rem' }}>Verified Urgent Cases</h2>
                    <p className="text-muted" style={{ textAlign: 'center', marginBottom: '3rem' }}>Every case below has been rigorously cross-checked with the treating hospital.</p>

                    <div className="campaign-grid">
                        {campaigns.map(campaign => (
                            <CampaignCard key={campaign.id} campaign={campaign} onDonate={setSelectedCampaign} />
                        ))}
                    </div>
                </section>
            </div>

            {selectedCampaign && (
                <CheckoutModal
                    campaign={selectedCampaign}
                    onClose={() => setSelectedCampaign(null)}
                    onSuccess={(amount) => handleDonationSuccess(amount, selectedCampaign.id)}
                />
            )}
        </>
    );
}

export default App;
