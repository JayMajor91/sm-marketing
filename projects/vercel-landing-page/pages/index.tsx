import Head from 'next/head';
import { useState } from 'react';
import { FaRocket, FaChartLine, FaCog, FaPhone, FaEnvelope, FaMapMarkerAlt, FaCheckCircle } from 'react-icons/fa';

export default function Home() {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    company: '',
    phone: '',
    message: ''
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    // Handle form submission - integrate with your preferred service
    console.log('Form submitted:', formData);
    alert('Thank you! We\'ll contact you within 24 hours to discuss your AI automation needs.');
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  return (
    <>
      <Head>
        <title>AI Automation Services | Business Process Automation | Jay Franks</title>
        <meta name="description" content="Transform your business with custom AI automation solutions. Expert AI workflow automation, process optimization, and intelligent systems that save time and increase revenue." />
        <meta name="keywords" content="AI automations, business process automation, AI workflow automation, automated AI solutions, AI business automation services, custom AI automation development" />
        <meta name="author" content="Jay Franks" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        
        {/* Open Graph */}
        <meta property="og:title" content="AI Automation Services | Transform Your Business Processes" />
        <meta property="og:description" content="Expert AI automation solutions that streamline operations, reduce costs, and accelerate growth. Custom AI workflows for modern businesses." />
        <meta property="og:type" content="website" />
        <meta property="og:url" content="https://your-domain.vercel.app" />
        
        {/* Twitter Card */}
        <meta name="twitter:card" content="summary_large_image" />
        <meta name="twitter:title" content="AI Automation Services | Jay Franks" />
        <meta name="twitter:description" content="Transform your business with intelligent AI automation solutions. Custom workflows, process optimization, and measurable ROI." />
        
        {/* Schema Markup for Local Business */}
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify({
              "@context": "https://schema.org",
              "@type": "ProfessionalService",
              "name": "Jay Franks AI Automation Services",
              "description": "Expert AI automation services for business process optimization and intelligent workflow solutions",
              "url": "https://your-domain.vercel.app",
              "telephone": "+1-XXX-XXX-XXXX",
              "email": "jay@yourdomain.com",
              "address": {
                "@type": "PostalAddress",
                "addressLocality": "Your City",
                "addressRegion": "Your State",
                "addressCountry": "US"
              },
              "serviceArea": {
                "@type": "GeoCircle",
                "geoMidpoint": {
                  "@type": "GeoCoordinates",
                  "latitude": "YOUR_LATITUDE",
                  "longitude": "YOUR_LONGITUDE"
                },
                "geoRadius": "100000"
              },
              "offers": [
                {
                  "@type": "Service",
                  "name": "Custom AI Automation Development",
                  "description": "Tailored AI workflow solutions for business process optimization"
                },
                {
                  "@type": "Service", 
                  "name": "AI Business Process Automation",
                  "description": "Intelligent automation systems that reduce manual work and increase efficiency"
                },
                {
                  "@type": "Service",
                  "name": "AI Integration Consulting", 
                  "description": "Strategic AI implementation guidance for sustainable business growth"
                }
              ]
            })
          }}
        />
      </Head>

      <main className="min-h-screen bg-gray-50">
        {/* Hero Section */}
        <section className="bg-gradient-to-br from-blue-900 via-blue-800 to-indigo-900 text-white">
          <div className="container mx-auto px-6 py-20">
            <div className="max-w-4xl mx-auto text-center">
              <h1 className="text-5xl md:text-6xl font-bold mb-6 leading-tight">
                Transform Your Business with 
                <span className="text-blue-300 block mt-2">AI Automations</span>
              </h1>
              <p className="text-xl md:text-2xl mb-8 text-blue-100">
                Custom AI workflow solutions that eliminate repetitive tasks, reduce costs by up to 70%, 
                and accelerate your business growth with intelligent automation.
              </p>
              <div className="flex flex-col md:flex-row gap-4 justify-center">
                <a href="#contact" className="bg-orange-500 hover:bg-orange-600 text-white px-8 py-4 rounded-lg text-lg font-semibold transition-all transform hover:scale-105">
                  Get Your Free AI Automation Audit
                </a>
                <a href="#services" className="border-2 border-blue-300 text-blue-300 hover:bg-blue-300 hover:text-blue-900 px-8 py-4 rounded-lg text-lg font-semibold transition-all">
                  See How It Works
                </a>
              </div>
            </div>
          </div>
        </section>

        {/* Social Proof */}
        <section className="bg-white py-12">
          <div className="container mx-auto px-6">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-gray-800 mb-8">Trusted by Forward-Thinking Businesses</h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-4xl mx-auto">
                <div className="text-center">
                  <div className="text-4xl font-bold text-blue-600">300%+</div>
                  <div className="text-gray-600">Average ROI Increase</div>
                </div>
                <div className="text-center">
                  <div className="text-4xl font-bold text-green-600">40hrs</div>
                  <div className="text-gray-600">Saved Per Week</div>
                </div>
                <div className="text-center">
                  <div className="text-4xl font-bold text-orange-600">90%</div>
                  <div className="text-gray-600">Task Automation Rate</div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Services Section */}
        <section id="services" className="py-20 bg-gray-50">
          <div className="container mx-auto px-6">
            <div className="max-w-4xl mx-auto">
              <h2 className="text-4xl font-bold text-center text-gray-800 mb-12">
                AI Automation Solutions That Drive Results
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
                <div className="bg-white p-8 rounded-xl shadow-lg">
                  <FaRocket className="text-4xl text-blue-600 mb-4" />
                  <h3 className="text-2xl font-bold mb-4">Custom AI Workflows</h3>
                  <p className="text-gray-600 mb-6">
                    Tailored automation solutions that integrate seamlessly with your existing systems 
                    and eliminate manual processes.
                  </p>
                  <ul className="text-sm text-gray-700">
                    <li className="flex items-center mb-2">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      Process mapping & optimization
                    </li>
                    <li className="flex items-center mb-2">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      System integration
                    </li>
                    <li className="flex items-center">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      Performance monitoring
                    </li>
                  </ul>
                </div>

                <div className="bg-white p-8 rounded-xl shadow-lg">
                  <FaChartLine className="text-4xl text-green-600 mb-4" />
                  <h3 className="text-2xl font-bold mb-4">Business Intelligence</h3>
                  <p className="text-gray-600 mb-6">
                    AI-powered analytics and reporting that provide actionable insights 
                    for data-driven decision making.
                  </p>
                  <ul className="text-sm text-gray-700">
                    <li className="flex items-center mb-2">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      Automated reporting
                    </li>
                    <li className="flex items-center mb-2">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      Predictive analytics
                    </li>
                    <li className="flex items-center">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      Real-time dashboards
                    </li>
                  </ul>
                </div>

                <div className="bg-white p-8 rounded-xl shadow-lg">
                  <FaCog className="text-4xl text-orange-600 mb-4" />
                  <h3 className="text-2xl font-bold mb-4">Process Optimization</h3>
                  <p className="text-gray-600 mb-6">
                    Streamline operations with intelligent automation that adapts to your 
                    business needs and scales with growth.
                  </p>
                  <ul className="text-sm text-gray-700">
                    <li className="flex items-center mb-2">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      Workflow automation
                    </li>
                    <li className="flex items-center mb-2">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      Quality assurance
                    </li>
                    <li className="flex items-center">
                      <FaCheckCircle className="text-green-500 mr-2" />
                      Scalable solutions
                    </li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Benefits Section */}
        <section className="py-20 bg-white">
          <div className="container mx-auto px-6">
            <div className="max-w-6xl mx-auto">
              <h2 className="text-4xl font-bold text-center text-gray-800 mb-12">
                Why Choose AI Automation?
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-12 items-center">
                <div>
                  <h3 className="text-2xl font-bold mb-6 text-gray-800">Measurable Business Impact</h3>
                  <div className="space-y-6">
                    <div className="flex items-start">
                      <div className="bg-blue-100 p-2 rounded-lg mr-4">
                        <FaChartLine className="text-blue-600" />
                      </div>
                      <div>
                        <h4 className="font-bold text-lg">Increase Revenue</h4>
                        <p className="text-gray-600">Automate sales processes and customer engagement to boost conversion rates by 40%+</p>
                      </div>
                    </div>
                    <div className="flex items-start">
                      <div className="bg-green-100 p-2 rounded-lg mr-4">
                        <FaCog className="text-green-600" />
                      </div>
                      <div>
                        <h4 className="font-bold text-lg">Reduce Costs</h4>
                        <p className="text-gray-600">Eliminate manual processes and reduce operational expenses by up to 70%</p>
                      </div>
                    </div>
                    <div className="flex items-start">
                      <div className="bg-orange-100 p-2 rounded-lg mr-4">
                        <FaRocket className="text-orange-600" />
                      </div>
                      <div>
                        <h4 className="font-bold text-lg">Scale Faster</h4>
                        <p className="text-gray-600">Handle 10x more work with the same team through intelligent automation</p>
                      </div>
                    </div>
                  </div>
                </div>
                <div className="bg-gradient-to-br from-blue-50 to-indigo-100 p-8 rounded-xl">
                  <h3 className="text-2xl font-bold mb-4 text-gray-800">Free AI Automation Assessment</h3>
                  <p className="text-gray-700 mb-6">
                    Discover exactly how AI automation can transform your business. 
                    Get a personalized strategy call and custom ROI projection.
                  </p>
                  <div className="space-y-3">
                    <div className="flex items-center">
                      <FaCheckCircle className="text-green-500 mr-3" />
                      <span>30-minute strategy session</span>
                    </div>
                    <div className="flex items-center">
                      <FaCheckCircle className="text-green-500 mr-3" />
                      <span>Custom automation roadmap</span>
                    </div>
                    <div className="flex items-center">
                      <FaCheckCircle className="text-green-500 mr-3" />
                      <span>ROI calculator & projections</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Contact Section */}
        <section id="contact" className="py-20 bg-gray-900 text-white">
          <div className="container mx-auto px-6">
            <div className="max-w-4xl mx-auto">
              <div className="text-center mb-12">
                <h2 className="text-4xl font-bold mb-4">Ready to Transform Your Business?</h2>
                <p className="text-xl text-gray-300">
                  Get your free AI automation assessment and discover how to save 40+ hours per week
                </p>
              </div>
              
              <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
                <div>
                  <h3 className="text-2xl font-bold mb-6">Get Started Today</h3>
                  <div className="space-y-4">
                    <div className="flex items-center">
                      <FaPhone className="text-blue-400 mr-4" />
                      <div>
                        <div className="font-semibold">Phone</div>
                        <div className="text-gray-300">+1 (XXX) XXX-XXXX</div>
                      </div>
                    </div>
                    <div className="flex items-center">
                      <FaEnvelope className="text-blue-400 mr-4" />
                      <div>
                        <div className="font-semibold">Email</div>
                        <div className="text-gray-300">jay@yourdomain.com</div>
                      </div>
                    </div>
                    <div className="flex items-center">
                      <FaMapMarkerAlt className="text-blue-400 mr-4" />
                      <div>
                        <div className="font-semibold">Service Area</div>
                        <div className="text-gray-300">Nationwide + Remote</div>
                      </div>
                    </div>
                  </div>
                </div>

                <form onSubmit={handleSubmit} className="bg-white p-8 rounded-xl text-gray-800">
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
                    <input
                      type="text"
                      name="name"
                      placeholder="Your Name"
                      value={formData.name}
                      onChange={handleChange}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                      required
                    />
                    <input
                      type="email"
                      name="email"
                      placeholder="Email Address"
                      value={formData.email}
                      onChange={handleChange}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                      required
                    />
                  </div>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
                    <input
                      type="text"
                      name="company"
                      placeholder="Company Name"
                      value={formData.company}
                      onChange={handleChange}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                    />
                    <input
                      type="tel"
                      name="phone"
                      placeholder="Phone Number"
                      value={formData.phone}
                      onChange={handleChange}
                      className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                    />
                  </div>
                  <textarea
                    name="message"
                    placeholder="Tell us about your automation needs..."
                    value={formData.message}
                    onChange={handleChange}
                    rows={4}
                    className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500 mb-6"
                    required
                  ></textarea>
                  <button
                    type="submit"
                    className="w-full bg-orange-500 hover:bg-orange-600 text-white py-3 px-6 rounded-lg text-lg font-semibold transition-all transform hover:scale-105"
                  >
                    Get My Free AI Automation Assessment
                  </button>
                </form>
              </div>
            </div>
          </div>
        </section>

        {/* Footer */}
        <footer className="bg-black text-white py-8">
          <div className="container mx-auto px-6 text-center">
            <p>&copy; 2026 Jay Franks AI Automation Services. All rights reserved.</p>
            <p className="text-gray-400 mt-2">Transforming businesses through intelligent automation</p>
          </div>
        </footer>
      </main>
    </>
  );
}