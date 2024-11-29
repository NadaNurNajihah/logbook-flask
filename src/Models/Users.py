from src.Models.Supabase import Supabase
class Users(Supabase):
    def getUsers(self):
        response = (
            self.supabase.table("users")
                .select("*")
                .order("id")
                .execute()
        )
        return response.data


    def getUserById(self,id):
        response = (
            self.supabase.table("users")
                .select("*")
                .eq("id",id)
                .execute()
        )
        return response.data
    
    def getUserByEmail(self,email):
        response = (
            self.supabase.table("users")
                .select("*")
                .eq("email",email)
                .execute()
        )
        return response.data
    
    def createUser(self,data):
        response = (
            self.supabase.table("users")
                .insert(data)
                .execute()
        )
        return response.data

    def updateUser(self,id,data):
        response = (
            self.supabase.table("users")
                .update(data)
                .eq("id",id)
                .execute()
        )
        return response.data
    
    def deleteUser(self,id):
        response = (
            self.supabase.table("users")
                .delete()
                .eq("id",id)
                .execute()
        )
        return response.data



    
