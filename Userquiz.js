export default{
    template:`
    <div>
    <table class="table">
        <thead>
        <tr>
            <th scope="col">Quiz User ID</th>
            <th scope="col">Quiz Name</th>
            <th scope="col">User Name</th>
            <th scope="col">Attempted Status</th>
            <th scope="col">Remarks</th>
            <th scope="col">Score</th>
        </tr>
        </thead>
        <tbody>
            <tr v-for="(quiz, index) in userquiz">
                <th scope="row">{{ index + 1 }}</th>
                <td>{{ quiz.quiz_name }}</td>
                <td>{{ quiz.user_name }}</td>
                <td>{{ quiz.attempted_status }}</td>
                <td>{{ quiz.remarks }}</td>
                <td>{{ quiz.score }}</td>
            </tr>
        </tbody>
    </table>
    <div class = "row border">
        <div class = "text-end my-2">
            <button @click="csvExport" class ="btn-secondary">Download CSV</button>
        </div>
    </div>
    </div>
   `,
    data: function(){
        return {
            userquiz: []
        }
       },
    mounted() {
    this.loaduserquiz();  
    },
    methods:{
    loaduserquiz(){
        fetch('/api/get',{
            method: "GET",
            headers:{
                "Content-Type": "application/json",
                "Authentication-Token":localStorage.getItem('auth_token')
            }
        })
        .then(response => response.json())
        .then(data=> this.userquiz = data)
    },
    csvExport(){
        fetch('/api/export')
        .then(response=>response.json())
        .then(data =>{
            window.location.href=`/api/csv_result/${data.id}`
            })
    }


    }
}
