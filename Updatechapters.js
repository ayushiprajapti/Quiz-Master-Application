export default {
    props: ["chapterId"],
    template:`
    <div>
        <h2 class='my-2'>Update Chapter!</h2>
        <div class="row border" style="width:50%; margin: auto;">
                <h2 class="my-2">Update Chapter</h2>
                <div class="mb-3">
                    <label for="name" class="form-label">Name</label>
                    <input type="name" class="form-control" id="name" v-model="chapterData.name">
                </div>
                <div class="mb-3">
                    <label for="description" class="form-label">Description</label>
                    <textarea class="form-control" id="description" v-model="chapterData.description" rows="3"></textarea>
                </div>
                <div class="mb-3 text-end">
                    <button @click="Updatechapter" class="btn btn-primary">Update</button>
                </div>
        </div>
    </div>
   `,
   data: function()
   {
        return{
            chapterData: {
                name: '',
                description: ''        
                } 
            }
    },
    methods:
    {
        Updatechapter()
        {
            console.log("chapter ID:", this.$route.params.id);
            fetch(`/api/update_chapter/${this.$route.params.id}`, 
            {
                method: "PUT",
                headers:{
                    "Content-Type":"application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                },
                body: JSON.stringify(this.chapterData)
            })
            .then(response => response.json())
            .then(data => {
                alert(data.message);
                this.$router.push({ path: '/dashboard' })
            })
            .catch(error => console.error("Error updating chapter:", error));
        }
    }
}