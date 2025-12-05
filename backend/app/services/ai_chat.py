import asyncio

async def generate_chat_response(message: str) -> str:
    await asyncio.sleep(1)
    
    lower_msg = message.lower()
    
    if any(word in lower_msg for word in ['scared', 'worried', 'nervous', 'anxiety']):
        return "It's completely natural to feel this way before a major procedure. You are in excellent hands with our partner hospitals, and we'll be with you every step of the way. Is there something specific worrying you that we can discuss?"
    
    elif any(word in lower_msg for word in ['cost', 'price', 'expensive']):
        return "I understand cost is a major factor. Your estimated package is between $5,500 - $7,000, which includes the surgery and basic hospital stay. Would you like me to break down what's included in the 'Standard' vs 'Premium' packages?"
    
    elif any(word in lower_msg for word in ['recovery', 'after', 'hotel']):
        return "For recovery, we recommend a 14-day stay. The Grand Hyatt offers special medical beds and is just 5 minutes from the specialized spinal clinic. Staying close ensures comfort and easy access for your follow-up visits."

    elif any(word in lower_msg for word in ['flight', 'travel', 'ticket']):
        return "We can help coordinate flights that offer wheelchair assistance and extra legroom for your comfort. Based on your timeline, we suggest arriving 3 days before your procedure to settle in. Shall I show you some flight options?"
        
    elif any(word in lower_msg for word in ['pain', 'hurt']):
        return "Your comfort is our priority. The hospital has a dedicated pain management team to ensure you are comfortable post-surgery. If you are experiencing severe pain right now, please let us know immediately or contact local emergency services."
        
    else:
        return "I'm here to support your journey. Whether it's about your treatment plan, travel logistics, or just to chat, feel free to ask. How can I assist you right now?"
