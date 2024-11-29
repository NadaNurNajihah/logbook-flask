from supabase import create_client, Client
class Supabase:
    url: str = "https://vbnoxxqfufzoroufbfys.supabase.co"
    key: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZibm94eHFmdWZ6b3JvdWZiZnlzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3MzI4NDY2NjgsImV4cCI6MjA0ODQyMjY2OH0.qOYTmiIvb7iZoUNnXsWKtsUXkobAGyISHDIe8SOQbCM"

    def __init__(self):
        self.supabase: Client = create_client(self.url, self.key)

