export default{
    template:`
    <div>
        <h2 class="my-2">Questions!</h2>
        <div class="row border">
            <div class = "col-8 border" style="height: 750px; overflow-y: scroll" v-if="userData.roles && userData.roles.includes('Admin')">
                <h1 class="my-2">Explore questions</h1>
                <div v-for="c in questions" class="card mt-2">
                    <div class="card-body bg-info-subtle text-info-emphasis">
                        <h5 class="card-title">{{c.question_statement}}</h5>
                        <p class="card-text">{{c.option_1}}</p>
                        <p class="card-text">{{c.option_2}}</p>
                        <p class="card-text">{{c.option_3}}</p>
                        <p class="card-text">{{c.option_4}}</p>
                        <p class="card-text">{{c.correct_answer}}</p>
                        <button @click="deletequestion(c.id)" class="btn btn-danger btn-sm">Delete</button>
                    </div>
                </div>
            </div>
            <div class = "col-4 border" style="height: 750px;" v-if="userData.roles && userData.roles.includes('Admin')">
                <h2 class="my-2">Create question</h2>
                <div class="mb-3">
                    <label for="question_statement" class="form-label">Question Statement</label>
                    <input type="name" class="form-control" id="question_statement" v-model="questionData.question_statement">
                </div>
                <div class="mb-3">
                    <label for="option_1" class="form-label">Option_1</label>
                    <input type="name" class="form-control" id="option_1" v-model="questionData.option_1">
                </div>
                <div class="mb-3">
                    <label for="option_2" class="form-label">Option_2</label>
                    <input type="name" class="form-control" id="option_2" v-model="questionData.option_2">
                </div>
                <div class="mb-3">
                    <label for="option_3" class="form-label">Option_3</label>
                    <input type="name" class="form-control" id="option_3" v-model="questionData.option_3">
                </div>
                <div class="mb-3">
                    <label for="option_4" class="form-label">Option_4</label>
                    <input type="name" class="form-control" id="option_4" v-model="questionData.option_4">
                </div>
                <div class="mb-3">
                    <label for="correct_answer" class="form-label">Correct Answer</label>
                    <input type="name" class="form-control" id="correct_answer" v-model="questionData.correct_answer">
                </div>
                <div class="mb-3 text-end">
                    <button @click="createquestion" class="btn btn-primary">Create</button>
                </div>
            </div>
            <div classstyle="height: 750px; overflow-y: scroll" v-if="userData.roles && userData.roles.includes('User')">
                <h1 class="my-2">Attempt Quiz</h1>
                <form @submit.prevent = 'submitQuiz'>
                        <div v-for="(c, idx) in questions" :key="c.id" class="card mt-2">
                            <div class="card-body bg-info-subtle text-info-emphasis">
                                <h5 class="card-title">{{c.question_statement}}</h5>
                                <div>
                                    <div v-for="opt in ['option_1', 'option_2', 'option_3', 'option_4']" :key="opt">
                                        <label>
                                            <input type="radio"
                                                :name="'q' + c.id"
                                                :value="opt"
                                                v-model="userAnswers[idx]"
                                            >
                                            {{c[opt]}}
                                        </label>
                                    </div>
                                </div>
                            </div>
                        </div>
                    <button type="submit" class="btn btn-success mt-3">Submit Quiz</button>
                </form>
            </div>
        </div>
    </div>
   `,
   data: function(){
    return {
        userData: '',
        questions: null,
        questionData: {
            question_statement: '',
            option_1: '',
            option_2: '',
            option_3: '',
            option_4: '',
            correct_answer: '',
        },
        userAnswers: []
    }
   },
   mounted(){
    this.loadquestion()
    this.loadUser()
   },
   methods:{
        createquestion(){
            fetch( `/api/create_question`,{
                method: 'POST',
                headers:{
                    "Content-Type":"application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                },
                body:JSON.stringify({
                    ...this.questionData,
                    quiz_id: this.$route.params.id
                })
            })
            .then(response => response.json())
            .then(data=>{
                this.loadquestion()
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
            .then(data=> this.userData = data)    
        },
        loadquestion(){
            fetch(`/api/questions/${this.$route.params.id}`,{
                method: "GET",
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data => {
                this.questions = data;
                this.userAnswers = Array(data.length).fill("")})
        },
        deletequestion(question_id){
            fetch(`/api/delete_question/${question_id}`,{
                method:'DELETE',
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data=> {
                alert(data.message);
                this.loadquestion();
            })            
        },
        submitQuiz(){
            const answers = this.questions.map((q, idx) => ({
                question_id: q.id,
                selected_answer: this.userAnswers[idx]
            }));
            fetch(`/api/submit_quiz/${this.$route.params.id}`,{
                method:'POST',
                headers:{
                    "Content-Type": "application/json",
                    "Authentication-Token":localStorage.getItem('auth_token')
                },
                body: JSON.stringify({ answers })
            })
            .then(response => response.json())
            .then(data=> {
                alert(data.message);
                this.$router.push(`/view_score/${this.$route.params.id}`);
            }) 
        },
    }
}