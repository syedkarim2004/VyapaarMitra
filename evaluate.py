"""Replay the five scripted scenarios via the same local HTTP handler as the UI."""
import json
import threading
from http.client import HTTPConnection
from http.server import HTTPServer
from app import Handler


class QuietHandler(Handler):
    def log_message(self, *args):
        pass


def run():
    base = dict(status='New', aadhaar='Yes', pan='Yes', gst='No', gstin='Unknown')
    cases = [
        ('Changed fact', {'pan':'No'}, 'Needs clarification', 'PAN','Missing'),
        ('Changed fact', {'pan':'Yes'}, 'Mock application summary', 'PAN','Reported present'),
        ('Missing information', {'status':'Unknown'}, 'Needs clarification','Prior registration','Unresolved'),
        ('Ambiguity', {'gst':'Unknown'}, 'Mock referral','GSTIN applicability','Conditional'),
        ('Unmet requirement', {'gst':'Yes','gstin':'No'}, 'Needs clarification','GSTIN','Missing'),
        ('Human referral', {'records':['Existing Udyam']}, 'Mock referral','Prior registration','Unresolved')]
    passed = set()
    with HTTPServer(('127.0.0.1', 0), QuietHandler) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        try:
            for case, patch, action, item, state in cases:
                conn = HTTPConnection(*server.server_address, timeout=3)
                conn.request('POST','/assess',json.dumps({**base, **patch}),{'Content-Type':'application/json'})
                response = conn.getresponse()
                result = json.load(response)
                conn.close()
                matches = [r for r in result['checklist'] if r['item']==item and r['state']==state]
                if response.status!=200 or result['action']!=action or not matches:
                    raise AssertionError((case, result))
                if case=='Human referral' and result['reportedHistory']!='New':
                    raise AssertionError('Lost owner history')
                print(case, item, state, result['action'],sep=' | ')
                passed.add(case)
        finally:
            server.shutdown()
    print(len(passed),'scenarios passed in',len(cases),'requests')


if __name__ == '__main__':
    run()
