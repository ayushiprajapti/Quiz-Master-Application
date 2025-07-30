export default{
    template:`
    <div>
        <h2 class="my-2">Quiz!</h2>
        <div class="row border">
            <div class = "col-8 border" style="height: 750px; overflow-y: scroll" v-if="userData.roles && userData.roles.includes('Admin')">
                <h1 class="my-2">Explore Quiz</h1>
                <div v-for="q in quiz" class="card mt-2">
                    <div class="card-body bg-info-subtle text-info-emphasis">
                        <h5 class="card-title">{{q.name}}</h5>
                        <p class="card-text">{{q.description}}</p>
                        <p class="card-text">{{q.time_duration}}</p>
                        <button :to="{name: 'questions', params:{id: q.id}}" @click='questions(q.id)' class="btn btn-info btn-sm">Check Questions</button>
                        <router-link v-if="userData.roles && userData.roles.includes('Admin')" :to="{name: 'update_quiz', params:{id: q.id}}" class="btn btn-info btn-sm">Update</router-link>
                        <button v-if="userData.roles && userData.roles.includes('Admin')" @click="deleteQuiz(q.id)" class="btn btn-danger btn-sm">Delete</button>
                    </div>
                </div>
            </div>
            <div class = "col-4 border" style="height: 750px;" v-if="userData.roles && userData.roles.includes('Admin')">
                <h2 class="my-2">Create Quiz</h2>
                <div class="mb-3">
                    <label for="name" class="form-label">Name</label>
                    <input type="name" class="form-control" id="name" v-model="QuizData.name">
                </div>
                <div class="mb-3">
                    <label for="description" class="form-label">Description</label>
                    <textarea class="form-control" id="description" v-model="QuizData.description" rows="3"></textarea>
                </div>
                <div class="mb-3">
                    <label for="time_duration" class="form-label">Time Duration</label>
                    <input type="time_duration" class="form-control" id="time_duration" v-model="QuizData.time_duration" rows="3"></textarea>
                </div>
                <div class="mb-3 text-end">
                    <button @click="createQuiz" class="btn btn-primary">Create</button>
                </div>
            </div>
            <div class style="height: 750px; overflow-y: scroll" v-if="userData.roles && userData.roles.includes('User')">
                <h1 class="my-2">Explore Quiz</h1>
                <div v-for="q in quiz" class="card mt-2">
                    <div class="card-body bg-info-subtle text-info-emphasis">
                        <h5 class="card-title">{{q.name}}</h5>
                        <p class="card-text">{{q.description}}</p>
                        <p class="card-text">{{q.time_duration}}</p>
                        <button :to="{name: 'questions', params:{id: q.id}}" @click='questions(q.id)' class="btn btn-info btn-sm">Check Questions</button>
                    </div>
                </div>
            </div>
        </div>
    </div>
   `,
   data: function(){
    return {
        userData: '',
        quiz: null,
        QuizData: {
            name: '',
            description: '',
        },
        userquiz:null
    }
   },
    mounted(){
    this.loadQuiz()
    this.loadUser()
   },
   methods:{
        createQuiz(){
            fetch( `/api/create_quiz`,{
                method: 'POST',
                headers:{
                    "Content-Type":"application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                },
                body:JSON.stringify({
                    ...this.QuizData,
                    chapter_id: this.$route.params.id
                })
            })
            .then(response => response.json())
            .then(data=>{
                this.loadQuiz()
            })
        },
        loadUser(){
            fetch('/api/home', {
                method: "GET",
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data=>this.userData = data)
        },
        loadQuiz(){
            console.log("Chapter ID:", this.$route.params.chapter_id);
            console.log("Route Params:", this.$route.params);
            fetch(`/api/quiz/${this.$route.params.id}`,{
                method: "GET",
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data => {
                console.log("Fetched quizzes:", data);
                this.quiz = data})     
        },
        deleteQuiz(Quiz_id){
            fetch(`/api/delete/${Quiz_id}`,{
                method:'DELETE',
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data=> {
                alert(data.message);
                this.loadQuiz();
            })            
        },
        questions(Quiz_id){
            fetch(`/api/review/${Quiz_id}`,{
                method:'PATCH',
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data=> {
                alert(data.message);
                this.loadQuiz();
                this.$router.push({ name: 'questions', params: { id: Quiz_id } });
                
            })            
        }       
    }
}
   