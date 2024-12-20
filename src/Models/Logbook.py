from src.Models.Supabase import Supabase
class Logbook(Supabase):
    def getLogbook(self):
        response = (
            self.supabase.table("logbook")
                .select("*")
                .execute()
        )
        return response.data


    def getLogbookById(self,id):
        response = (
            self.supabase.table("logbook")
                .select("*")
                .eq("id",id)
                .execute()
        )
        return response.data
    
    def getLogbookByAbsenId(self,absen_id):
        response = (
            self.supabase.table("logbook")
                .select("*")
                .eq("absen_id",absen_id)
                .execute()
        )
        return response.data
    
    def createLogbook(self,data):
        response = (
            self.supabase.table("logbook")
                .insert(data)
                .execute()
        )
        return response.data

    def updateLogbook(self,id,data):
        response = (
            self.supabase.table("logbook")
                .update(data)
                .eq("id",id)
                .execute()
        )
        return response.data
    
    def deleteLogbook(self,id):
        response = (
            self.supabase.table("logbook")
                .delete()
                .eq("id",id)
                .execute()
        )
        return response.data
        


    
