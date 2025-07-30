export default {
    template: `
        <div class="container mt-4">
            <h2>Your Quiz Attempts</h2>
            <div v-if="attempts.length === 0" class="text-muted">
                You haven't attempted any quizzes yet.
            </div>
            <div v-for="attempt in attempts" :key="attempt.quiz_id" class="card mt-3 p-3">
                <h5>{{ attempt.quiz_name }}</h5>
                <p><strong>Quiz ID:</strong> {{ attempt.quiz_id }}</p>
                <p><strong>Status:</strong> {{ attempt.status }}</p>
                <p><strong>Score:</strong> {{ attempt.score }}</p>
                <p><strong>Remarks:</strong> {{ attempt.remarks || "No remarks added" }}</p>
                <router-link :to="'/report_card/' + attempt.quiz_id" class="btn btn-outline-primary btn-sm">
                    View Full Report
                </router-link>
            </div>
        </div>
    `,
    data() {
        return {
            attempts: []
        };
    },
    mounted() {
        this.fetchAllAttempts();
    },
    methods: {
        fetchAllAttempts() {
            fetch('/api/all_attempts', {
                method: 'GET',
                headers: {
                    "Authentication-Token": localStorage.getItem('auth_token')
                }
            })
            .then(response => response.json())
            .then(data => {
                this.attempts = data;
            })
            .catch(error => {
                console.error("Error fetching attempts:", error);
            });
        }
    }
};
