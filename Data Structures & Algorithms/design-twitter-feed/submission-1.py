class User:
    def __init__(self, userId : int):
        self.userId = userId
        self.tweets = []
        self.following = set()

class Twitter:

    def __init__(self):
        self.users = {}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.users:
            self.users[userId] = User(userId)

        self.time += 1
        self.users[userId].tweets.append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        if userId not in self.users:
            return []

        user = self.users[userId]

        heap = []

        # Include the user's own tweets and followed users' tweets
        for followeeId in user.following | {userId}:

            if followeeId not in self.users:
                continue

            tweets = self.users[followeeId].tweets

            if tweets:
                time, tweetId = tweets[-1]

                heapq.heappush(
                    heap,
                    (-time, tweetId, followeeId, len(tweets) - 1)
                )

        result = []

        while heap and len(result) < 10:

            time, tweetId, followeeId, index = heapq.heappop(heap)

            result.append(tweetId)

            # Add the next most recent tweet from this user
            if index > 0:
                next_time, next_tweetId = self.users[followeeId].tweets[index - 1]

                heapq.heappush(
                    heap,
                    (-next_time, next_tweetId, followeeId, index - 1)
                )

        return result
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.users:
            self.users[followerId] = User(followerId)

        if followeeId not in self.users:
            self.users[followeeId] = User(followeeId)

        self.users[followerId].following.add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.users:
            self.users[followerId].following.discard(followeeId)
        
