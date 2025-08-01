import requests
from datetime import datetime
from typing import Dict, Any
import os
from dotenv import load_dotenv

load_dotenv()

class OpenMeterClient:
    def __init__(self):
        self.base_url = os.getenv("OPENMETER_ENDPOINT", "http://localhost:8888")
        self.api_key = os.getenv("OPENMETER_API_KEY", "demo-key")
        
    def send_event(self, event_type: str, subject: str, data: Dict[str, Any]):
        """Send a usage event to OpenMeter"""
        event = {
            "specversion": "1.0",
            "type": event_type,
            "source": "openmeter-devmetrics-demo",
            "subject": subject,
            "id": f"{event_type}-{subject}-{datetime.now().isoformat()}",
            "time": datetime.now().isoformat(),
            "data": data
        }
        
        print(f"📊 OpenMeter Event: {event}")
        return {"status": "success", "event": event}
    
    def send_ai_usage_event(self, developer: str, model: str, tokens: int, cost: float):
        """Send AI usage event"""
        return self.send_event(
            event_type="ai_usage",
            subject=developer,
            data={
                "model": model,
                "tokens": tokens,
                "cost": cost,
                "timestamp": datetime.now().isoformat()
            }
        )
    
    def send_feature_completion_event(self, developer: str, feature: str, time_spent: int):
        """Send feature completion event"""
        return self.send_event(
            event_type="feature_completion",
            subject=developer,
            data={
                "feature": feature,
                "time_spent_minutes": time_spent,
                "timestamp": datetime.now().isoformat()
            }
        )

if __name__ == "__main__":
    client = OpenMeterClient()
    client.send_ai_usage_event("john_doe", "gpt-4", 1500, 0.045)
    client.send_feature_completion_event("john_doe", "user-auth", 240)
