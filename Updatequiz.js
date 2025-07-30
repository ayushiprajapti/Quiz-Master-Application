export default {
    props: ["quizId"],
    template:`
    <div>
        <h2 class='my-2'>Update Quiz!</h2>
        <div class="row border" style="width:50%; margin: auto;">
                <h2 class="my-2">Update Quiz</h2>
                <div class="mb-3">
                    <label for="name" class="form-label">Name</label>
                    <input type="name" class="form-control" id="name" v-model="quizData.name">
                </div>
                <div class="mb-3">
                    <label for="description" class="form-label">Description</label>
                    <textarea class="form-control" id="description" v-model="quizData.description" rows="3"></textarea>
                </div>
                <div class="mb-3">
                    <label for="time_duration" class="form-label">Time Duration</label>
                    <input type="time_duration" class="form-control" id="time_duration" v-model="quizData.time_duration" rows="3"></textarea>
                </div>
                <div class="mb-3 text-end">
                    <button @click="Updatequiz" class="btn btn-primary">Update</button>
                </div>
        </div>
    </div>
   `,
   data: function()
   {
        return{
            quizData: {
                name: '',
                description: '',
                time_duration: ''        
                } 
            }
    },
    methods:
    {
        Updatequiz()
        {
            console.log("quiz ID:", this.$route.params.id);
            fetch(`/api/update/${this.$route.params.id}`, 
            {
                method: "PUT",
                headers:{
                    "Content-Type":"application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                },
                body: JSON.stringify(this.quizData)
            })
            .then(response => response.json())
            .then(data => {
                alert(data.message);
                this.$router.push({ path: '/dashboard' })
            })
            .catch(error => console.error("Error updating quiz:", error));
        }
    }
}