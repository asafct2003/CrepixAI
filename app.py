from flask import Flask, render_template, request, jsonify
import random
import re
import os
from openai import OpenAI

# Initialize OpenAI client (set your API key here or as environment variable)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "YOUR_API_KEY_HERE"))

app = Flask(__name__)

class CrepixAI:
    def __init__(self):
        self.business_ideas = {
            'eco_fashion': [
                {
                    'name': 'ReFibre Loop',
                    'description': 'A brand turning discarded fabrics into premium streetwear',
                    'target_audience': 'Eco-conscious millennials and Gen Z',
                    'monetization': 'Direct-to-consumer sales, limited drops, premium pricing'
                },
                {
                    'name': 'GreenThread Studio',
                    'description': 'Subscription box for sustainable fashion designers',
                    'target_audience': 'Fashion enthusiasts and sustainability advocates',
                    'monetization': 'Monthly subscription, designer partnerships, exclusive collections'
                },
                {
                    'name': 'EcoFit Wear',
                    'description': 'Recycled gymwear line with digital wardrobe tracking',
                    'target_audience': 'Fitness enthusiasts and tech-savvy consumers',
                    'monetization': 'App subscriptions, clothing sales, data insights'
                }
            ],
            'tech_health': [
                {
                    'name': 'MindSync AI',
                    'description': 'AI-powered mental wellness companion with personalized therapy',
                    'target_audience': 'Working professionals and students',
                    'monetization': 'Freemium app, premium therapy sessions, corporate partnerships'
                },
                {
                    'name': 'VitalTrack Pro',
                    'description': 'Wearable device that predicts health issues before they occur',
                    'target_audience': 'Health-conscious individuals and seniors',
                    'monetization': 'Device sales, health data insights, insurance partnerships'
                },
                {
                    'name': 'NutriGenie',
                    'description': 'AI nutritionist that creates personalized meal plans based on DNA',
                    'target_audience': 'Health enthusiasts and people with dietary restrictions',
                    'monetization': 'Subscription service, meal kit partnerships, genetic testing'
                }
            ],
            'sustainability': [
                {
                    'name': 'CarbonCoin',
                    'description': 'Blockchain platform that rewards users for carbon-neutral activities',
                    'target_audience': 'Environmentally conscious individuals and businesses',
                    'monetization': 'Transaction fees, carbon credit trading, corporate partnerships'
                },
                {
                    'name': 'GreenSpace AI',
                    'description': 'Smart city planning tool using AI to optimize urban sustainability',
                    'target_audience': 'City planners, architects, and government agencies',
                    'monetization': 'SaaS licensing, consulting services, data analytics'
                },
                {
                    'name': 'EcoReward',
                    'description': 'Gamified app that incentivizes sustainable lifestyle choices',
                    'target_audience': 'Eco-conscious consumers and families',
                    'monetization': 'In-app purchases, brand partnerships, reward program fees'
                }
            ]
        }
        
        self.brand_elements = {
            'names': [
                'Nexus', 'Pulse', 'Vertex', 'Flux', 'Prism', 'Catalyst', 'Momentum', 'Zenith',
                'Apex', 'Nova', 'Quantum', 'Fusion', 'Dynamic', 'Vital', 'Core', 'Edge'
            ],
            'taglines': [
                'Where Innovation Meets Impact',
                'Redefining Tomorrow, Today',
                'Your Vision, Amplified',
                'Building the Future, One Idea at a Time',
                'Empowering Dreams, Creating Reality',
                'The Future Starts Here',
                'Innovation Without Limits',
                'Transforming Ideas into Impact'
            ],
            'colors': [
                {'primary': '#6366F1', 'secondary': '#8B5CF6', 'accent': '#06B6D4', 'mood': 'Modern, tech-forward'},
                {'primary': '#10B981', 'secondary': '#34D399', 'accent': '#F59E0B', 'mood': 'Fresh, growth-oriented'},
                {'primary': '#EF4444', 'secondary': '#F97316', 'accent': '#FBBF24', 'mood': 'Bold, energetic'},
                {'primary': '#3B82F6', 'secondary': '#6366F1', 'accent': '#8B5CF6', 'mood': 'Professional, trustworthy'},
                {'primary': '#8B5CF6', 'secondary': '#A855F7', 'accent': '#EC4899', 'mood': 'Creative, innovative'}
            ]
        }

    def generate_business_ideas(self, topic, industry=None):
        """Generate 3-5 unique business ideas based on topic and industry"""
        ideas = []
        
        if topic.lower() in ['eco', 'sustainability', 'green', 'environment']:
            ideas = self.business_ideas['sustainability']
        elif topic.lower() in ['tech', 'technology', 'ai', 'health', 'fitness']:
            ideas = self.business_ideas['tech_health']
        elif topic.lower() in ['fashion', 'clothing', 'style', 'apparel']:
            ideas = self.business_ideas['eco_fashion']
        else:
            # Generate custom ideas based on topic
            ideas = self._generate_custom_ideas(topic)
        
        return ideas[:5]  # Return up to 5 ideas

    def _generate_custom_ideas(self, topic):
        """Generate custom business ideas for any topic"""
        base_ideas = [
            {
                'name': f'{random.choice(self.brand_elements["names"])} {topic.title()}',
                'description': f'AI-powered platform revolutionizing {topic} industry',
                'target_audience': f'{topic} enthusiasts and professionals',
                'monetization': 'Subscription model, premium features, enterprise partnerships'
            },
            {
                'name': f'{topic.title()}Connect',
                'description': f'Community-driven marketplace for {topic} services',
                'target_audience': f'{topic} service providers and consumers',
                'monetization': 'Transaction fees, premium listings, advertising'
            },
            {
                'name': f'Smart{topic.title()}',
                'description': f'Intelligent automation tools for {topic} workflows',
                'target_audience': f'{topic} professionals and businesses',
                'monetization': 'SaaS licensing, consulting, custom solutions'
            }
        ]
        return base_ideas

    def create_brand_identity(self, business_name):
        """Create brand identity elements for a business"""
        color_scheme = random.choice(self.brand_elements['colors'])
        tagline = random.choice(self.brand_elements['taglines'])
        
        brand_identity = {
            'name': business_name,
            'tagline': tagline,
            'colors': color_scheme,
            'typography': 'Modern sans-serif (Inter, Poppins)',
            'logo_mood': 'Clean, minimalist, memorable',
            'brand_voice': 'Confident, innovative, approachable'
        }
        
        return brand_identity

    def generate_strategy(self, business_idea):
        """Generate business strategy and action plan"""
        monetization_models = [
            'Freemium with premium features',
            'Subscription-based recurring revenue',
            'Marketplace with transaction fees',
            'Direct-to-consumer sales',
            'B2B enterprise licensing',
            'Advertising and partnerships'
        ]
        
        marketing_strategies = [
            'Content marketing and thought leadership',
            'Social media influencer partnerships',
            'SEO and organic growth',
            'Paid advertising on relevant platforms',
            'Community building and user-generated content',
            'Partnership with complementary businesses'
        ]
        
        action_roadmap = [
            'Validate your idea with target customers through surveys and interviews',
            'Build a minimum viable product (MVP) and test with early adopters',
            'Develop your brand identity and create compelling marketing materials'
        ]
        
        return {
            'monetization': random.choice(monetization_models),
            'marketing': random.choice(marketing_strategies),
            'roadmap': action_roadmap
        }

    def generate_ai_ideas(self, topic, industry=None):
        """Generate AI-powered business ideas using OpenAI"""
        try:
            prompt = f"""
            You are CrepixAI, an advanced startup assistant. Generate 3-5 unique, innovative business ideas for the topic: "{topic}".
            Industry context: {industry or 'general'}
            
            For each idea, provide:
            - Creative business name
            - Brief description (1-2 sentences)
            - Target audience
            - Monetization strategy
            
            Format as JSON with this structure:
            {{
                "ideas": [
                    {{
                        "name": "Business Name",
                        "description": "Description",
                        "target_audience": "Target audience",
                        "monetization": "Revenue model"
                    }}
                ]
            }}
            
            Make ideas unique, scalable, and market-ready. Focus on innovation and modern trends.
            """
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1000,
                temperature=0.8
            )
            
            # Parse the AI response
            import json
            try:
                ai_ideas = json.loads(response.choices[0].message.content)
                return ai_ideas.get('ideas', [])
            except:
                # Fallback to structured response parsing
                content = response.choices[0].message.content
                return self._parse_ai_response(content)
                
        except Exception as e:
            print(f"OpenAI API error: {e}")
            # Fallback to local idea generation
            return self.generate_business_ideas(topic, industry)

    def _parse_ai_response(self, content):
        """Parse AI response into structured format"""
        ideas = []
        lines = content.split('\n')
        current_idea = {}
        
        for line in lines:
            line = line.strip()
            if line.startswith('Name:') or line.startswith('Business Name:'):
                if current_idea:
                    ideas.append(current_idea)
                current_idea = {'name': line.split(':', 1)[1].strip()}
            elif line.startswith('Description:'):
                current_idea['description'] = line.split(':', 1)[1].strip()
            elif line.startswith('Target:'):
                current_idea['target_audience'] = line.split(':', 1)[1].strip()
            elif line.startswith('Revenue:'):
                current_idea['monetization'] = line.split(':', 1)[1].strip()
        
        if current_idea:
            ideas.append(current_idea)
        
        return ideas[:5]  # Return up to 5 ideas

    def generate_ai_brand(self, business_name):
        """Generate AI-powered brand identity"""
        try:
            prompt = f"""
            You are CrepixAI, a brand strategist. Create a complete brand identity for: "{business_name}"
            
            Provide:
            - Creative tagline (1-2 words, memorable)
            - Color palette (3 colors: primary, secondary, accent with hex codes)
            - Brand mood/voice (2-3 words describing personality)
            - Typography style (font family suggestion)
            - Logo concept (brief description)
            
            Format as JSON:
            {{
                "tagline": "Tagline",
                "colors": {{
                    "primary": "#hex",
                    "secondary": "#hex", 
                    "accent": "#hex",
                    "mood": "Brand mood"
                }},
                "typography": "Font family",
                "logo_mood": "Logo concept",
                "brand_voice": "Brand personality"
            }}
            """
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.7
            )
            
            import json
            try:
                return json.loads(response.choices[0].message.content)
            except:
                # Fallback to local brand generation
                return self.create_brand_identity(business_name)
                
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self.create_brand_identity(business_name)

# Initialize CrepixAI
crepix_ai = CrepixAI()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_ideas', methods=['POST'])
def generate_ideas():
    data = request.get_json()
    topic = data.get('topic', '')
    industry = data.get('industry', '')
    
    # Try AI-powered generation first, fallback to local if API key not set
    if os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_API_KEY") != "YOUR_API_KEY_HERE":
        ideas = crepix_ai.generate_ai_ideas(topic, industry)
    else:
        ideas = crepix_ai.generate_business_ideas(topic, industry)
    
    return jsonify({
        'success': True,
        'ideas': ideas,
        'message': f'Generated {len(ideas)} innovative ideas for {topic}!'
    })

@app.route('/create_brand', methods=['POST'])
def create_brand():
    data = request.get_json()
    business_name = data.get('business_name', '')
    
    # Try AI-powered generation first, fallback to local if API key not set
    if os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_API_KEY") != "YOUR_API_KEY_HERE":
        brand_identity = crepix_ai.generate_ai_brand(business_name)
    else:
        brand_identity = crepix_ai.create_brand_identity(business_name)
    
    return jsonify({
        'success': True,
        'brand': brand_identity
    })

@app.route('/generate_strategy', methods=['POST'])
def generate_strategy():
    data = request.get_json()
    business_idea = data.get('business_idea', '')
    
    strategy = crepix_ai.generate_strategy(business_idea)
    
    return jsonify({
        'success': True,
        'strategy': strategy
    })

@app.route('/refine', methods=['POST'])
def refine():
    data = request.get_json()
    original_idea = data.get('original_idea', '')
    improvements = data.get('improvements', [])
    
    # Enhanced refinement logic
    refined_idea = {
        'original': original_idea,
        'improvements': improvements,
        'refined_version': f"Enhanced {original_idea} with market validation and competitive analysis",
        'reasoning': "Based on market research and user feedback, this refined version addresses key pain points and includes scalable growth strategies."
    }
    
    return jsonify({
        'success': True,
        'refined': refined_idea
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

