from src.Models.Supabase import Supabase
class Absen(Supabase):
    def getAbsen(self):
        response = (
            self.supabase.table("absen")
                .select("*")
                .order("id", desc=True)
                .execute()
        )
        return response.data

    def getAbsenWithUser(self, user=None, tanggal_awal=None, tanggal_akhir=None):
        query = self.supabase.table("absen").select("*, users(name)")
        print(user)
        if user:
            query = query.in_("user_id", user)
        if tanggal_awal:
            query = query.gte("tanggal", tanggal_awal)
        if tanggal_akhir:
            query = query.lte("tanggal", tanggal_akhir)
        response = query.execute()
        return response.data
    


    def getAbsenByUserId(self, id):
        response = (
            self.supabase.table("absen")
                .select("*")
                .eq("user_id",id)
                .order("id", desc=True)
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
        


    
