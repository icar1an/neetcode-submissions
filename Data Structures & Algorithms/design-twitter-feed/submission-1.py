class Twitter:

    def __init__(self):
        self.tweets: dict[int, list[int]] = {}
        self.followers: dict[int, set[int]] = {}
        self.time: int = 0

    def create_user(self, userId: int):
        if userId not in self.tweets:
            self.tweets[userId] = []
            self.followers[userId] = set()

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.create_user(userId)

        heapq.heappush(self.tweets[userId], (self.time, tweetId))

        if len(self.tweets[userId])> 10:
            heapq.heappop(self.tweets[userId])

        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        if userId not in self.tweets:
            return []
        
        heap = []

        for pair in self.tweets[userId]:
            heapq.heappush_max(heap, pair)

        for uid in self.followers[userId]:
            for pair in self.tweets[uid]:
                heapq.heappush_max(heap, pair)

        res = []

        while heap and len(res) < 10:
            res.append(heapq.heappop_max(heap)[1])

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.create_user(followerId)  
        self.create_user(followeeId)

        self.followers[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followers[followerId]:
            self.followers[followerId].remove(followeeId)

        
