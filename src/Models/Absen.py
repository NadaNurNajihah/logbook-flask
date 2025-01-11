from src.Models.Supabase import Supabase
class Absen(Supabase):
    def getAbsen(self):
        response = (
            self.supabase.table("absen")
                .select("*")
                .execute()
        )
        return response.data

    def getAbsenWithUser(self):
        response = (
            self.supabase.table("absen")
                .select("*, users(name)")
                .execute()
        )
        return response.data


    def getAbsenByUserId(self, id):
        response = (
            self.supabase.table("absen")
                .select("*")
                .eq("user_id",id)
                .execute()
        )
        return response.data

    def getAbsenById(self,id):
        response = (
            self.supabase.table("absen")
                .select("*")
                .eq("id",id)
                .execute()
        )
        return response.data
    
    def getAbsenByEmail(self,email):
        response = (
            self.supabase.table("absen")
                .select("*")
                .eq("email",email)
                .execute()
        )
        return response.data
    
    def createAbsen(self,data):
        response = (
            self.supabase.table("absen")
                .insert(data)
                .execute()
        )
        return response.data

    def updateAbsen(self,id,data):
        response = (
            self.supabase.table("absen")
                .update(data)
                .eq("id",id)
                .execute()
        )
        return response.data
    
    def deleteAbsen(self,id):
        response = (
            self.supabase.table("absen")
                .delete()
                .eq("id",id)
                .execute()
        )
        return response.data
        


    
